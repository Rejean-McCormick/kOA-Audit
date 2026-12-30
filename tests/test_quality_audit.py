import json
import os
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch
from koa_audit import quality_audit as q
from koa_audit import ai_export as ae

class QualityTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(dir=Path.cwd());self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name);self.c=self.root/'campaign';self.base=self.c/'001-example'/'snapshot'
        content={
            'src/a.py':b'from src import b\ndef foo(a):\n    return b.value(a)\n',
            'src/b.py':b'from src import a\ndef value(x):\n    return x\n',
            'src/__init__.py':b'',
            'README.md':b'# Test\n[broken](not-present.md)\n',
            'data/records.json':b'[{"id":1,"ref":10},{"id":1,"ref":11}]',
            'data/target.json':b'[{"id":10}]',
            'data/bad.json':b'{bad',
            'tests/test_sample.py':b'import unittest\nclass T(unittest.TestCase):\n    def test_ok(self): self.assertTrue(True)\n',
            'package.json':b'{"dependencies":{"example":"1.0"}}',
        }
        self.rows={}
        for name,data in content.items():
            p=self.base/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data);self.rows[name]={'path':name,'sha256':q.sha(data),'bytes':len(data)}
        mf=self.base.parent/'snapshot-manifest.json'
        q.write(mf,{'files':list(self.rows.values()),'skipped':[],'not_atomic_snapshot':True})
        self.meta={'format':ae.CAMPAIGN,'id':'campaign-unit','finished_at':'2026-12-22','repos':[{'repo':'example','status':'CAPTURED','manifest_sha256':q.sha(mf.read_bytes()),'tools':[],'captured_files':len(content)}],'axes':{},'rules':{},'tools':{}}
        q.write(self.c/'campaign.json',self.meta);q.write(self.c/'observations.json',[])
        self.policy=self.root/'policy.json'
        q.write(self.policy,{'format':'koa.audit.quality-policy.v1','repositories':{'example':{'required_paths':['src/a.py'],'forbidden_imports':[{'id':'boundary','from_prefix':'src/a.py','to_prefix':'src/b.py'}],'json_invariants':[{'id':'data','file':'data/records.json','required_fields':['id'],'unique_fields':['id'],'references':[{'field':'ref','target_file':'data/target.json','target_field':'id'}]}]}},'cases':[],'cross_repository':[]})
    def run_quality(self,**kwargs):
        dest=self.root/'quality'
        with patch.object(ae,'inside_git',return_value=False):
            result=q.run(self.c,dest,self.policy,**kwargs)
        return dest,result
    def test_static_restore_and_policy(self):
        dest,m=self.run_quality()
        r=q.read(dest/'001-example.json')
        self.assertEqual(r['static']['snapshot']['verified_files'],len(self.rows))
        self.assertEqual(r['restore']['status'],'PASS')
        self.assertIn(['src/a.py','src/b.py'],r['static']['architecture']['cycles'])
        self.assertEqual(r['static']['architecture']['declared_boundary_checks'][0]['match_count'],1)
        self.assertEqual(r['invariants'][0]['status'],'FAIL')
        self.assertEqual(r['invariants'][0]['unresolved_references'],1)
        self.assertEqual(r['invariants'][0]['duplicate_values'],1)
        self.assertTrue(any(x['status']=='PARSE_ERROR' for x in r['static']['data']['format_checks']))
        self.assertTrue(r['static']['knowledge']['relative_link_issues'])
        self.assertEqual(len(r['axis_status']),len(q.AXES))
        self.assertEqual(next(x['status'] for x in r['axis_status'] if x['axis']=='resilience'),'UNKNOWN_NO_EXECUTED_SCENARIO')
    def test_tampered_capture_partial(self):
        (self.base/'src/a.py').write_text('changed',encoding='utf8')
        dest,m=self.run_quality()
        r=q.read(dest/'001-example.json')
        self.assertFalse(r['static']['snapshot']['all_captured_files_verified'])
        self.assertEqual(r['restore']['status'],'FAIL')
    def test_copy_test_and_benchmark_and_fault(self):
        cfg=q.read(self.policy)
        common={'repo':'example','enabled':True,'executable':'python','expected_exit':0,'timeout_seconds':30}
        cfg['cases']=[
            dict(common,id='unittest',axis='coverage',mode='test',args=['-m','unittest','discover','-s','tests'],min_tests=1),
            dict(common,id='timing',axis='performance',mode='benchmark',args=['-c','print(42)'],repeats=2),
            dict(common,id='fault',axis='resilience',mode='python_network_fault',args=['-c',"import socket; assert socket.socket().connect_ex(('192.0.2.1',80))==10051"]),
        ]
        q.write(self.policy,cfg)
        dest,m=self.run_quality(execute=True,python=sys.executable)
        cases=q.read(dest/'001-example.json')['scenarios']
        self.assertEqual([x['status'] for x in cases],['PASS','MEASURED_NO_THRESHOLD','PASS'])
        self.assertEqual(cases[0]['samples'][0]['test_summary']['tests'],1)
        self.assertTrue((dest/'private-logs/example/timing/01/console.txt').exists())
    def test_bundle_and_tamper(self):
        dest,m=self.run_quality();out=self.root/'full.zip'
        with patch.object(ae,'inside_git',return_value=False):
            manifest=q.export_bundle(self.c,out,quality=dest)
            self.assertEqual(manifest['quality_format'],q.FORMAT)
            with zipfile.ZipFile(out) as z:
                for f in manifest['files']:self.assertEqual(q.sha(z.read(f['path'])),f['sha256'])
                self.assertIn('quality/001-example.json',z.namelist())
                self.assertTrue(all('private-logs' not in n and '/snapshot/' not in n for n in z.namelist()))
            (dest/'001-example.json').write_text('{}',encoding='utf8')
            with self.assertRaises(ValueError):q.export_bundle(self.c,self.root/'bad.zip',quality=dest)
            self.assertFalse((self.root/'bad.zip').exists())
    def test_path_and_review(self):
        for v in ('../x','C:/x','a\\b','/x'):
            with self.assertRaises(ValueError):q.rel(v)
        p=self.root/'review.json'
        q.write(p,{'format':'koa.audit.quality-review.v1','reviews':[{'repo':'example','axis':'knowledge','id':'review','status':'PASS'}]})
        with self.assertRaises(ValueError):q.review_records(p,{'example'})
    def test_import_and_coverage_projection(self):
        f=self.root/'coverage.info'
        f.write_text('SF:src/a.py\nDA:1,0\nLF:2\nLH:1\nend_of_record\n',encoding='utf8')
        cfg=q.read(self.policy);cfg['evidence_imports']=[{'repo':'example','id':'js-coverage','axis':'coverage','kind':'lcov','file':str(f)}]
        q.write(self.policy,cfg)
        d,_=self.run_quality()
        r=q.read(d/'001-example.json')
        self.assertEqual(r['imported_reports'][0]['projection']['totals']['LF'],2)
        v=self.root/'coverage.json'
        q.write(v,{'totals':{'num_statements':3},'files':{'src/a.py':{'summary':{'num_statements':2,'covered_lines':1,'num_branches':2,'covered_branches':1},'missing_lines':[2]},'tests/test_sample.py':{'summary':{'num_statements':1,'covered_lines':1}}}})
        result=q.coverage_projection(v,self.base)
        self.assertEqual(result['production_candidate_totals']['line_percent'],50)
    def test_cli_quality_argument(self):
        import argparse
        p=argparse.ArgumentParser();ae.add_arguments(p)
        args=p.parse_args(['--campaign','x','--out','y.zip','--quality-dir','quality'])
        self.assertEqual(args.quality_dir,Path('quality'))
    def test_run_no_approval_records_block(self):
        cfg=q.read(self.policy);cfg['cases']=[{'repo':'example','id':'test','axis':'coverage','mode':'test','enabled':True,'args':['-c','raise SystemExit(99)']}];q.write(self.policy,cfg)
        d,_=self.run_quality()
        self.assertEqual(q.read(d/'001-example.json')['scenarios'][0]['reason'],'EXECUTION_NOT_APPROVED')
if __name__=='__main__':unittest.main()
