import json, subprocess, tempfile, unittest
from pathlib import Path
from koa_audit.campaign import snapshot, findings, anomaly, update_register, scan_one, make_report
from unittest.mock import patch
class CampaignTests(unittest.TestCase):
    def test_snapshot_uncommitted_nonignored(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t);r=p/'repo';r.mkdir();subprocess.run(['git','init','-q',str(r)],check=True)
            (r/'a.py').write_text('x = 1\n');(r/'.gitignore').write_text('ignored.txt\n');(r/'ignored.txt').write_text('ignored')
            m=snapshot(r,p/'copy',50)
            self.assertTrue(m['dirty']);self.assertIsNone(m['head']);self.assertTrue((p/'copy/a.py').exists())
            self.assertFalse((p/'copy/ignored.txt').exists());self.assertFalse((p/'copy/.git').exists());self.assertEqual((r/'a.py').read_text(),'x = 1\n')
    def test_normalizers(self):
        self.assertEqual(findings('gitleaks',[{'RuleID':'r','File':'x','StartLine':1,'Secret':'DO NOT COPY'}]),[{'id':'r','path':'x','line':1,'severity':'REVIEW'}])
        self.assertEqual(findings('syft',{'artifacts':[{}]}),[])
        self.assertEqual(findings('trivy',{'SchemaVersion':2,'Results':[{'Target':'a','Vulnerabilities':[{'VulnerabilityID':'CVE-X'}]}]})[0]['id'],'CVE-X')
        with self.assertRaises(ValueError):findings('semgrep',{'bad':True})
    def test_register_no_auto_close(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/'register.json';r=anomaly('repo','ruff',{'id':'E1','path':'a.py','line':1},Path(t));update_register(p,[r],'run1')
            j=json.loads(p.read_bytes());j['records'][r['id']]['status']='FALSE_POSITIVE';p.write_text(json.dumps(j))
            update_register(p,[r],'run2');j=json.loads(p.read_bytes());q=j['records'][r['id']]
            self.assertEqual(q['status'],'FALSE_POSITIVE');self.assertTrue(q['reobserved_after_decision']);self.assertEqual(q['observations'],2)
            update_register(p,[],'run3');self.assertEqual(json.loads(p.read_bytes())['records'][r['id']]['last_seen'],'run2')
    def test_unavailable_unknown(self):
        with tempfile.TemporaryDirectory() as t:
            with patch('koa_audit.campaign.tool',return_value=None):
                r,items=scan_one('semgrep',Path(t),Path(t),10)
                self.assertEqual(r['status'],'UNAVAILABLE');self.assertIsNone(r['findings_count']);self.assertEqual(items,[])
    def test_malformed_report_not_pass(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)
            with patch('koa_audit.campaign.tool',return_value=['fake']),patch('koa_audit.campaign.run_cmd',return_value={'exit':0}):
                result,items=scan_one('ruff',p,p,10)
                self.assertEqual(result['status'],'ERROR_INVALID_OR_MISSING_REPORT');self.assertIsNone(result['findings_count'])
    def test_empty_inventory_is_unknown_not_pass(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t);copy=p/'snapshot';copy.mkdir();out=p/'reports';out.mkdir()
            (out/'syft.json').write_text(json.dumps({'artifacts':[]}))
            with patch('koa_audit.campaign.tool',return_value=['fake']),patch('koa_audit.campaign.run_cmd',return_value={'exit':0}):
                result,items=scan_one('syft',copy,out,10)
                self.assertEqual(result['status'],'INVENTORY_EMPTY_REVIEW_REQUIRED')
                self.assertIsNone(result['findings_count'])
                self.assertEqual(result['packages_reported'],0)
                result,items=scan_one('grype',copy,out,10)
                self.assertEqual(result['status'],'PREREQUISITE_EMPTY_SBOM')
                self.assertIsNone(result['findings_count'])
    def test_semgrep_relative_snapshot_target(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t);copy=p/'snapshot';copy.mkdir();out=p/'reports';out.mkdir()
            (out/'semgrep.json').write_text(json.dumps({'results':[],'errors':[]}))
            with patch('koa_audit.campaign.tool',return_value=['fake']),patch('koa_audit.campaign.run_cmd',return_value={'exit':0}) as call:
                result,items=scan_one('semgrep',copy,out,10)
                self.assertEqual(call.call_args.args[0][-1],'.')
                self.assertEqual(call.call_args.args[1],copy)
                self.assertEqual(result['status'],'NO_FINDINGS_REPORTED')
    def test_report_unknown(self):
        m=make_report({'id':'run','repos':[{'repo':'r','status':'CAPTURED','tools':[{'tool':'trivy','status':'UNAVAILABLE','findings_count':None}]}],'axes':{'security':[]}})
        self.assertIn('UNKNOWN',m);self.assertIn('No universal score',m)
if __name__=='__main__':unittest.main()
