import json, tempfile, unittest
from pathlib import Path
from koa_audit.extended_audit import scan,normalize,safe_out,combine
class ExtendedAuditTests(unittest.TestCase):
    def test_native(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);(root/'a.py').write_text('import b\n');(root/'b.py').write_text('import a\n');(root/'c.py').write_text('import a\n');(root/'bad.py').write_text('def (\n')
            r=scan(root);self.assertEqual(r['python_import_cycles'],[['a.py','b.py']]); self.assertEqual(r['exact_duplicate_source_groups'],[['b.py','c.py']]);self.assertEqual(r['findings'][0]['kind'],'python_syntax');self.assertFalse(r['limits']['coverage_measured'])
            with self.assertRaises(ValueError):safe_out(root,root/'report.json')
    def test_import(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/'r.json';p.write_text(json.dumps({'results':[{'check_id':'rule','path':'x.py','start':{'line':2},'extra':{'severity':'ERROR'}}]}))
            r=normalize('semgrep',p);self.assertEqual(r['findings'][0]['id'],'rule')
            p.write_text(json.dumps(r));self.assertEqual(len(combine([p])['reports']),1)
            with self.assertRaises(ValueError):normalize('trivy',p)
if __name__=='__main__':unittest.main()
