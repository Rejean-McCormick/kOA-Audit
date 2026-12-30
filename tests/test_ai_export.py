import hashlib
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch
from koa_audit import ai_export as a

def put(root, rel, v):
    p=root/rel;p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(v),encoding='utf-8')
    return hashlib.sha256(p.read_bytes()).hexdigest()

class ExportTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(dir=Path.cwd())
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.c=self.root/'campaign';self.c.mkdir()
        self.rd='001-example'
        self.secret='UNIQUE_SECRET_NEVER_EXPORT_xyz123'
        self.id='4'*64
        self.repo={'repo':'example','status':'CAPTURED','captured_files':1,'tools':[]}
        self.repo['manifest_sha256']=put(self.c,self.rd+'/snapshot-manifest.json',{'files':[{'path':'src/a.py','sha256':'a'*64,'bytes':20}],'skipped':[]})
        self.add_report('gitleaks',[{'RuleID':'generic-api-key','File':'src/a.py','StartLine':1,'Secret':self.secret,'Match':self.secret}])
        self.add_report('ruff',[{'code':'F821','filename':'src/a.py','location':{'row':1},'message':self.secret}])
        self.add_report('semgrep',{'results':[{'check_id':'test-rule','path':'src/a.py','extra':{'message':self.secret,'lines':self.secret}}]})
        self.add_report('native',{'format':'koa.audit.extended.v1','metrics':{'source_files':1},'python_absolute_import_edges':[{'from':'src/a.py','to':'src/b.py'}]})
        self.add_report('trivy',{'SchemaVersion':2})
        self.add_report('syft',{'artifacts':[{'name':'example-package','version':'1.0'}]})
        self.add_report('grype',{'matches':[]})
        self.add_report('dependency-cruiser',{'modules':[{'source':'a.js','dependencies':[{'resolved':'b.js','couldNotResolve':True}]}]})
        self.add_report('coverage-import',{'format':'koa.audit.extended.v1','tool':'coverage','metrics':{'line_rate':'0.8'},'findings':[]},'imported/coverage.json')
        self.save_meta()
        put(self.c,'observations.json',[{'id':self.id,'repo':'example','tool':'ruff','status':'REVIEW_REQUIRED','observation':{'id':'F821','path':'src/a.py','line':1,'message':self.secret}}])
        (self.c/'report.md').write_text(self.secret,encoding='utf8')
        (self.c/self.rd/'snapshot').mkdir()
        (self.c/self.rd/'snapshot'/'secret.py').write_text(self.secret,encoding='utf8')
    def add_report(self,t,v,rel=None):
        rel=rel or self.rd+'/reports/'+t+'.json'
        self.repo['tools'].append({'tool':t,'status':'OBSERVATIONS_RECORDED','findings_count':1,'report':rel if rel.startswith('imported/') else t+'.json','report_sha256':put(self.c,rel,v)})
    def save_meta(self):
        put(self.c,'campaign.json',{'format':a.CAMPAIGN,'id':'campaign-test','finished_at':'2026-12-22','scope_sha256':'1'*64,'repos':[self.repo],'axes':{},'tools':{},'rules':{}})
    def do_export(self,**kw):
        out=self.root/'result.zip'
        # Test harness may itself run inside a Git checkout; production guard tested separately.
        with patch.object(a,'inside_git',return_value=False):
            return out,a.export(self.c,out,**kw)
    def test_full_and_private(self):
        reg=self.root/'register.json'
        put(self.root,'register.json',{'format':'koa.audit.anomaly-register.v1','records':{self.id:{'repo':'example','tool':'ruff','status':'FALSE_POSITIVE','decisions':[{'status':'FALSE_POSITIVE','reason':self.secret,'evidence':self.secret}]}}})
        e=self.root/'tests';e.mkdir()
        (e/'pytest.xml').write_text('<testsuite><testcase classname="x" name="test_a"/><testcase name="test_b"><failure>'+self.secret+'</failure></testcase></testsuite>',encoding='utf8')
        put(e,'results.json',{'status':'CURRENT_SCOPE_PASS_LEGACY_BLOCKED','blocked_historical':13,'counts':{'tests':2}})
        out,m=self.do_export(baseline=self.c,register_path=reg,evidence=[e])
        self.assertEqual(m['evidence_gaps'],[])
        with zipfile.ZipFile(out) as z:
            self.assertIsNone(z.testzip())
            for f in m['files']:
                b=z.read(f['path'])
                self.assertEqual(a.sha(b),f['sha256'])
                self.assertNotIn(self.secret.encode(),b)
            self.assertFalse(any('/snapshot/' in n for n in z.namelist()))
            self.assertEqual(json.loads(z.read('comparison.json'))['observation_ids_reobserved'],[self.id])
            n=json.loads(z.read('current/repositories/001-example/reports/04-native.json'))
            self.assertEqual(n['projection']['import_edges'][0]['to'],'src/b.py')
            self.assertEqual(json.loads(z.read('test-evidence/01/pytest-cases.json'))['cases'][1]['state'],'FAILURE')
            self.assertEqual(json.loads(z.read('decisions/register.json'))['records'][0]['status'],'FALSE_POSITIVE')
        with self.assertRaises(ValueError):a.export(self.c,out)
    def test_bad_report_hash_is_gap(self):
        (self.c/self.rd/'reports'/'ruff.json').write_text('[]',encoding='utf8')
        _,m=self.do_export()
        self.assertTrue(any(r['state']=='MISSING_OR_INVALID_REPORT' and r['scope'].endswith('/ruff') for r in m['evidence_gaps']))
    def test_no_output_inside_input_or_git(self):
        with self.assertRaises(ValueError):a.export(self.c,self.c/'inside.zip')
        checkout=self.root/'checkout';(checkout/'.git').mkdir(parents=True)
        with self.assertRaises(ValueError):a.export(self.c,checkout/'inside.zip')
    def test_path_traversal(self):
        with self.assertRaises(ValueError):a.local(self.c,'../secret.json')
        with self.assertRaises(ValueError):a.local(self.c,'C:/secret.json')
        self.assertEqual(a.path('C:/Users/person/key.txt'),'[EXTERNAL_PATH_REDACTED]')
    def test_incomplete_campaign(self):
        j=json.loads((self.c/'campaign.json').read_text());j.pop('finished_at')
        put(self.c,'campaign.json',j)
        with self.assertRaises(ValueError):self.do_export()
