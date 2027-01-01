"""Offline tests: all build, selected build, cached failures, rollback and safety."""
from __future__ import annotations

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from koa_audit.publication_snapshots import (
    Capture, _publish_from_captures, allowed_repositories, keep_current_publication, rollback,
    selected_repositories,
)


class PublicationTests(unittest.TestCase):
    def test_known_only_public(self):
        with TemporaryDirectory() as t:
            t = Path(t)
            (t/'in.json').write_text(json.dumps([
                {'github_repo':'Owner/Alpha','scope':'PUBLIC'},
                {'github_repo':'Owner/Private','scope':'PRIVATE'},
            ]))
            (t/'extras.json').write_text(json.dumps([{'github_repo':'Owner/Kolor','scope':'PUBLIC'}]))
            allowed = allowed_repositories(t/'in.json', t/'extras.json')
            self.assertEqual(allowed, ['Owner/Alpha','Owner/Kolor'])
            self.assertEqual(selected_repositories(allowed,'selected','Kolor,Alpha'), ['Owner/Kolor','Owner/Alpha'])
            with self.assertRaises(ValueError):
                selected_repositories(allowed,'selected','../../escape')

    def capture(self, name: str):
        return Capture(name, 'a'*40, {'README.md': f'# {name}\n<iframe src="https://evil.com"></iframe>'},
                       wiki_revision='b'*40, wiki={'Home.md': 'Hello wiki'})

    def build(self, docs: Path, repos: list[str], id: str, fetch=None):
        return _publish_from_captures(docs, repos, 'selected', fetch or self.capture,
                                      id, '2026-10-31T17:00:00Z')

    def test_snapshot_html_escapes_source_and_is_dated(self):
        with TemporaryDirectory() as tmp:
            docs = Path(tmp)/'docs'
            result = self.build(docs, ['Owner/Kolor'], '20261031T170000Z-1-1')
            self.assertEqual(result['capture_successes'],1)
            pages = result['repos'][0]['documents']
            self.assertEqual(len(pages),2)
            self.assertEqual(result['repos'][0]['wiki_revision'],'b'*40)
            html = (docs/'publications'/pages[0]['page']).read_text()
            self.assertNotIn('<iframe',html)
            self.assertIn('&lt;iframe',html)
            self.assertIn('2026-10-31T17:00:00Z', (docs/'publications'/'index.html').read_text())
            self.assertIn('gitbook',str(list((docs/'publications'/'releases').rglob('SUMMARY.md'))))
            self.assertTrue((docs/'data'/'publication-current.json').exists())

    def test_selected_retains_previous_source_without_copy_or_live_reload(self):
        with TemporaryDirectory() as tmp:
            docs = Path(tmp)/'docs'
            self.build(docs,['Owner/Kolor'],'20261031T170000Z-1-1')
            old = json.loads((docs/'publications'/'releases'/'20261031T170000Z-1-1'/'manifest.json').read_text())
            self.build(docs,['Owner/Karacter'],'20261031T170200Z-2-1')
            updated = json.loads((docs/'publications'/'releases'/'20261031T170200Z-2-1'/'manifest.json').read_text())
            by_repo = {r['repo']:r for r in updated['repos']}
            self.assertEqual(by_repo['Owner/Kolor']['status'],'retained')
            self.assertEqual(by_repo['Owner/Kolor']['documents'],old['repos'][0]['documents'])
            self.assertTrue((docs/'publications'/old['repos'][0]['documents'][0]['page']).exists())
            self.assertEqual(len(updated['repos']),2)
            summary = (docs/'publications'/'releases'/'20261031T170200Z-2-1'/'gitbook'/'SUMMARY.md').read_text()
            self.assertIn('Owner/Kolor', summary)
            self.assertIn('Owner/Karacter', summary)

    def test_failed_selected_repo_keeps_old_dated_copy(self):
        with TemporaryDirectory() as tmp:
            docs = Path(tmp)/'docs'
            self.build(docs,['Owner/Kolor'],'20261031T170000Z-1-1')
            def broken(name):
                if name == 'Owner/Kolor':
                    raise RuntimeError('live repo broken')
                return self.capture(name)
            result = self.build(docs,['Owner/Kolor','Owner/Karacter'],'20261031T170200Z-2-1',broken)
            by_repo = {r['repo']:r for r in result['repos']}
            self.assertEqual(by_repo['Owner/Kolor']['status'],'fallback')
            self.assertEqual(by_repo['Owner/Kolor']['revision'],'a'*40)
            self.assertTrue(by_repo['Owner/Kolor']['documents'])

    def test_late_capture_failure_cannot_conflict_with_retained_pages(self):
        owner = 'Rejean-McCormick/kOA-Digital-Ecosystem'
        with TemporaryDirectory() as tmp:
            docs = Path(tmp) / 'docs'
            publications = docs / 'publications'
            first = self.build(docs, [owner], '20261031T170000Z-1-1')
            old_doc = first['repos'][0]['documents'][0]
            old_html = (publications / old_doc['page']).read_bytes()
            old_rel = Path(*Path(old_doc['page']).parts[2:]).with_suffix('.md')
            old_md = (publications / 'releases' / first['release_id'] / 'gitbook' / old_rel).read_bytes()
            def collector(repo):
                if repo == owner:
                    return Capture(repo, 'c'*40, {'README.md': 'Changed but rejected'},
                                   graph_registry_text='{}', graph_inventory_text='[]')
                return self.capture(repo)
            result = self.build(docs, [owner, 'Owner/Karacter'], '20261031T170200Z-2-1', collector)
            record = next(x for x in result['repos'] if x['repo'] == owner)
            self.assertEqual(record['status'], 'fallback')
            self.assertEqual(record['revision'], 'a'*40)
            keep_current_publication(docs)
            active = publications / 'releases' / result['release_id']
            manifest = json.loads((active / 'manifest.json').read_bytes())
            record = next(x for x in manifest['repos'] if x['repo'] == owner)
            self.assertEqual((publications / record['documents'][0]['page']).read_bytes(), old_html)
            self.assertEqual((active / 'gitbook' / old_rel).read_bytes(), old_md)

    def test_render_failure_removes_partial_pages_and_does_not_commit_graph(self):
        owner = 'Rejean-McCormick/kOA-Digital-Ecosystem'
        from koa_audit import publication_snapshots as pub
        with TemporaryDirectory() as tmp:
            docs = Path(tmp) / 'docs'
            self.build(docs, [owner], '20261031T170000Z-1-1')
            def collector(repo):
                if repo == owner:
                    return Capture(repo, 'c'*40, {'README.md':'Changed'}, wiki_revision='d'*40,
                                   wiki={'Home.md':'Changed wiki'}, graph_registry_text='{}', graph_inventory_text='[]')
                return self.capture(repo)
            original = pub._write_doc
            def fail_after_write(dest, title, raw, repo, revision, source, **kwargs):
                result = original(dest, title, raw, repo, revision, source, **kwargs)
                if repo == owner and 'Home.md' in title:
                    raise OSError('render failure')
                return result
            with patch.object(pub, 'compile_public_graph', return_value={'owner_commit':'c'*40}), \
                 patch.object(pub, '_write_doc', side_effect=fail_after_write):
                result = self.build(docs, [owner, 'Owner/Karacter'], '20261031T170200Z-2-1', collector)
            self.assertEqual(next(x for x in result['repos'] if x['repo']==owner)['status'], 'fallback')
            self.assertFalse((docs/'data'/'graph-public.json').exists())
            keep_current_publication(docs)
            self.assertEqual(keep_current_publication(docs), [])

    def test_withdrawal_applies_to_public_copies_only(self):
        with TemporaryDirectory() as tmp:
            docs = Path(tmp) / 'docs'
            original = '# Overview\n## Ariane\nHidden text\n## Other\nVisible text\n'
            capture = Capture('Owner/Kolor', 'a'*40, {
                'README.md': original, 'docs/ariane.md': 'Withdrawn',
            })
            result = self.build(docs, [capture.repo], '20261031T170000Z-1-1', lambda _: capture)
            pages = result['repos'][0]['documents']
            self.assertEqual(len(pages), 1)
            self.assertEqual(pages[0]['projection'], 'filtered')
            self.assertEqual(capture.documents['README.md'], original)
            page = (docs/'publications'/pages[0]['page']).read_text(encoding='utf-8')
            self.assertIn('Visible text', page)
            self.assertNotIn('Hidden text', page)
            self.assertNotIn('ariane', page.casefold())

    def test_prune_still_refuses_conflicting_retained_page(self):
        with TemporaryDirectory() as tmp:
            docs = Path(tmp) / 'docs'
            first = self.build(docs, ['Owner/Kolor'], '20261031T170000Z-1-1')
            second = self.build(docs, ['Owner/Karacter'], '20261031T170200Z-2-1')
            rel = Path(*Path(first['repos'][0]['documents'][0]['page']).parts[2:])
            dest = docs/'publications'/'releases'/second['release_id']/rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text('conflicting data')
            with self.assertRaisesRegex(ValueError, 'Conflicting publication file'):
                keep_current_publication(docs)
            self.assertTrue((docs/'publications'/'releases'/first['release_id']/'manifest.json').is_file())

    def test_total_failure_never_advances_public_pointer(self):
        with TemporaryDirectory() as tmp:
            docs = Path(tmp)/'docs'
            self.build(docs,['Owner/Kolor'],'20261031T170000Z-1-1')
            before = (docs/'data'/'publication-current.json').read_text()
            def fail(name): raise RuntimeError('broken')
            with self.assertRaisesRegex(RuntimeError,'No selected'):
                self.build(docs,['Owner/Kolor'],'20261031T170200Z-2-1',fail)
            self.assertEqual(before, (docs/'data'/'publication-current.json').read_text())
            self.assertFalse((docs/'publications'/'releases'/'20261031T170200Z-2-1').exists())

    def test_prune_copies_retained_pages_and_preserves_provenance(self):
        with TemporaryDirectory() as tmp:
            docs = Path(tmp) / "docs"
            publications = docs / "publications"
            old_id = "20261031T170000Z-1-1"
            active_id = "20261031T170200Z-2-1"
            prior = self.build(docs, ["Owner/Kolor"], old_id)
            old_doc = prior["repos"][0]["documents"][0]
            old_html = (publications / old_doc["page"]).read_bytes()
            self.build(docs, ["Owner/Karacter"], active_id)
            manifest = publications / "releases" / active_id / "manifest.json"
            before = manifest.read_bytes()
            self.assertEqual(keep_current_publication(docs, preview=True), [old_id])
            self.assertEqual(manifest.read_bytes(), before)
            self.assertEqual(keep_current_publication(docs), [old_id])
            self.assertEqual(keep_current_publication(docs), [])
            self.assertEqual(sorted(p.name for p in (publications / "releases").iterdir()), [active_id])
            records = json.loads(manifest.read_bytes())["repos"]
            new_doc = next(r for r in records if r["repo"] == "Owner/Kolor")["documents"][0]
            self.assertEqual(new_doc, {**old_doc, "page": old_doc["page"].replace(old_id, active_id)})
            self.assertEqual((publications / new_doc["page"]).read_bytes(), old_html)

    def test_prune_rejects_missing_reference_before_deleting(self):
        with TemporaryDirectory() as tmp:
            docs = Path(tmp) / "docs"
            publications = docs / "publications"
            old_id = "20261031T170000Z-1-1"
            prior = self.build(docs, ["Owner/Kolor"], old_id)
            self.build(docs, ["Owner/Karacter"], "20261031T170200Z-2-1")
            (publications / prior["repos"][0]["documents"][0]["page"]).unlink()
            with self.assertRaisesRegex(ValueError, "Missing or unsafe"):
                keep_current_publication(docs)
            self.assertTrue((publications / "releases" / old_id / "manifest.json").is_file())

    def test_identical_sources_reuse_current_release_and_pointer(self):
        with TemporaryDirectory() as tmp:
            docs = Path(tmp) / "docs"
            active_id = "20261031T170000Z-1-1"
            self.build(docs, ["Owner/Kolor"], active_id)
            pointer = docs / "data" / "publication-current.json"
            original = pointer.read_bytes()
            result = _publish_from_captures(
                docs, ["Owner/Kolor"], "all", self.capture,
                "20261031T170200Z-2-1", "2026-10-31T17:02:00Z", reuse_unchanged=True,
            )
            self.assertEqual(result["release_id"], active_id)
            self.assertEqual(pointer.read_bytes(), original)
            self.assertEqual([p.name for p in (docs / "publications" / "releases").iterdir()], [active_id])

    def test_rollback_restores_published_pointer_without_rewriting_archive(self):
        with TemporaryDirectory() as tmp:
            docs = Path(tmp)/'docs'
            self.build(docs,['Owner/Kolor'],'20261031T170000Z-1-1')
            self.build(docs,['Owner/Karacter'],'20261031T170200Z-2-1')
            original = (docs/'publications'/'releases'/'20261031T170000Z-1-1'/'manifest.json').read_bytes()
            rollback(docs,'20261031T170000Z-1-1','2026-10-31T20:00:00Z')
            p=json.loads((docs/'data'/'publication-current.json').read_text())
            self.assertEqual(p['release_id'],'20261031T170000Z-1-1')
            self.assertTrue(p['rollback'])
            self.assertEqual(original,(docs/'publications'/'releases'/'20261031T170000Z-1-1'/'manifest.json').read_bytes())

    def test_invalid_release_rejected(self):
        with TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                self.build(Path(tmp),['Owner/Kolor'],'../../escape')


if __name__ == '__main__':
    unittest.main()
