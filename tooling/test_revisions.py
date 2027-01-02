"""Regression tests for immutable sources and independently editable revisions."""
import json
import tempfile
import unittest
from pathlib import Path
from build import blob_sha, records, render_article

class RevisionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.pkg = self.root / "articles/example"
        (self.pkg / "legacy").mkdir(parents=True)
        (self.root / "research").mkdir()
        (self.root / "research/queue.json").write_text('{"schema_version":1,"items":[]}')
        self.work = {
            "id":"ART-0001", "slug":"example", "title":"Example",
            "stage":"working-draft", "epistemic_status":"unassessed-by-noetica",
            "revision":"0.1.0", "body":"legacy/main.md", "review":"Provisional",
            "next_action":"Review", "rights":"Test fixture", "imported":"2026-12-12",
            "source":{"repository":"sguzman/ai-research-reports","commit":"a"*40,
                      "path":"data/md/example","files":[]}
        }
        for name, text in [("main.md","# Example\n\nOriginal body."),
                           ("article.yaml","title: Example\n"),
                           ("CHANGELOG.md","# Legacy history\n\nOriginal entry.")]:
            path = self.pkg / "legacy" / name
            path.write_text(text)
            self.work["source"]["files"].append({"name":name,"git_blob_sha":blob_sha(path)})

    def save(self):
        (self.pkg / "work.json").write_text(json.dumps(self.work))
        (self.root / "articles/catalog.json").write_text(json.dumps({"schema_version":1,"works":[self.work]}))

    def editable(self):
        (self.pkg / "current").mkdir()
        (self.pkg / "current/main.md").write_text("# Example\n\nRevised body.")
        (self.pkg / "current/CHANGELOG.md").write_text("# Editorial history\n\nNormalized headings.")
        self.work.update(body="current/main.md",revision_history="current/CHANGELOG.md")

    def absent(self):
        (self.pkg / "legacy/CHANGELOG.md").unlink()
        self.work["source"]["files"] = [f for f in self.work["source"]["files"] if f["name"] != "CHANGELOG.md"]
        self.work["source"]["history"] = "absent-at-pinned-source"

    def test_existing_legacy(self):
        self.save()
        records(self.root)
        render_article(self.root,self.root/"out",self.work)
        page = (self.root/"out/articles/example/index.html").read_text()
        self.assertIn("Original body.",page)
        self.assertIn("unchanged legacy source",page)

    def test_editable_with_inherited_history(self):
        self.editable()
        self.save()
        records(self.root)
        render_article(self.root,self.root/"out",self.work)
        page = (self.root/"out/articles/example/index.html").read_text()
        self.assertIn("Revised body.",page)
        self.assertNotIn("Original body.",page)
        self.assertIn("Original entry.",page)
        self.assertIn("Normalized headings.",page)

    def test_editable_without_inherited_history(self):
        self.editable()
        self.absent()
        self.save()
        records(self.root)
        render_article(self.root,self.root/"out",self.work)
        page = (self.root/"out/articles/example/index.html").read_text()
        self.assertIn("No inherited changelog exists",page)
        self.assertIn("Normalized headings.",page)

    def test_absent_requires_revision(self):
        self.absent()
        self.save()
        with self.assertRaisesRegex(ValueError,"Missing editorial revision"):
            records(self.root)

    def test_fake_history_rejected(self):
        self.editable()
        self.absent()
        (self.pkg/"legacy/CHANGELOG.md").write_text("Invented history")
        self.save()
        with self.assertRaisesRegex(ValueError,"Fabricated legacy changelog"):
            records(self.root)

    def test_missing_editable_history(self):
        self.editable()
        (self.pkg/"current/CHANGELOG.md").unlink()
        self.save()
        with self.assertRaisesRegex(ValueError,"Missing or empty editable changelog"):
            records(self.root)

    def test_immutable_tamper(self):
        self.editable()
        (self.pkg/"legacy/main.md").write_text("Altered original")
        self.save()
        with self.assertRaisesRegex(ValueError,"Immutable source mismatch"):
            records(self.root)

    def test_undeclared_missing_history(self):
        self.absent()
        del self.work["source"]["history"]
        self.save()
        with self.assertRaisesRegex(ValueError,"Legacy history manifest mismatch"):
            records(self.root)

    def test_root_cover_exclusion(self):
        self.editable()
        self.work["source"]["excluded_assets"] = [{"name":"cover.jpg","git_blob_sha":"b"*40,
            "size_bytes":123,"disposition":"source-only-unverified-rights","reason":"Unverified fixture"}]
        self.save()
        records(self.root)
        (self.pkg/"legacy/cover.jpg").write_bytes(b"not authorized")
        with self.assertRaisesRegex(ValueError,"Excluded asset unexpectedly present"):
            records(self.root)


    def test_nested_media_exclusion(self):
        self.editable()
        name = "media/media/rId37.png"
        self.work["source"]["excluded_assets"] = [{"name":name,"git_blob_sha":"b"*40,
            "size_bytes":123,"disposition":"source-only-unverified-rights","reason":"Unverified fixture"}]
        self.save()
        records(self.root)
        (self.pkg/"current/main.md").write_text("![Excluded](" + name + ")")
        with self.assertRaisesRegex(ValueError,"Body references excluded asset"):
            records(self.root)
        (self.pkg/"current/main.md").write_text("Revised body.")
        p = self.pkg/"legacy"/name
        p.parent.mkdir(parents=True)
        p.write_bytes(b"not authorized")
        with self.assertRaisesRegex(ValueError,"Excluded asset unexpectedly present"):
            records(self.root)

    def test_excluded_asset_traversal_rejected(self):
        self.editable()
        self.work["source"]["excluded_assets"] = [{"name":"media/media/../outside.png",
            "git_blob_sha":"b"*40,"size_bytes":123,
            "disposition":"source-only-unverified-rights","reason":"Unverified fixture"}]
        self.save()
        with self.assertRaisesRegex(ValueError,"Invalid excluded asset path"):
            records(self.root)

    def test_path_escape(self):
        self.work["body"] = "../outside.md"
        self.save()
        with self.assertRaisesRegex(ValueError,"Invalid body path"):
            records(self.root)

    def test_alternate_integrity(self):
        self.editable()
        self.absent()
        folder = self.pkg / "alternates/alternate-example"
        folder.mkdir(parents=True)
        files = []
        for name, content in [("main.md", "Alternate body"), ("article.yaml", "title: Alternate")]:
            p = folder / name
            p.write_text(content)
            files.append({"name":name,"git_blob_sha":blob_sha(p)})
        self.work["source"]["alternates"] = [{"slug":"alternate-example",
            "repository":"sguzman/ai-research-reports","commit":"a"*40,
            "path":"data/md/alternate-example","relationship":"alternate-conversion",
            "history":"absent-at-pinned-source","review":"Fixture","files":files}]
        self.save()
        records(self.root)
        render_article(self.root,self.root/"out",self.work)
        self.assertIn("Alternate conversion:",(self.root/"out/articles/example/index.html").read_text())
        (folder/"main.md").write_text("Altered")
        with self.assertRaisesRegex(ValueError,"Alternate source mismatch"):
            records(self.root)

    def native(self):
        import shutil
        shutil.rmtree(self.pkg / "legacy")
        self.editable()
        self.work.pop("imported")
        self.work.update(type="living-article",created="2026-12-12",
                         source={"kind":"native","queue_id":"RQ-0001"},
                         evidence="current/EVIDENCE.md")
        (self.pkg/"current/EVIDENCE.md").write_text("## Limitations\n\nNo verified findings.")
        self.queue("drafting")

    def queue(self, status, work_id="ART-0001"):
        (self.root/"research/queue.json").write_text(json.dumps({"schema_version":1,"items":[
            {"id":"RQ-0001","title":"Example research","status":status,"priority":1,
             "next_action":"Review","epistemic_status":"Provisional","work_id":work_id}]}))

    def treatises(self):
        self.editable()
        self.absent()
        self.work["source"].update(repository="sguzman/articles",
            commit="c264c26cdfbeb55fbaa230ab47a3875710cee183", path="data/done/example")
        for f in self.work["source"]["files"]:
            f["source_name"] = {"main.md":"example.md", "article.yaml":"articles.yaml"}[f["name"]]

    def test_treatises_source(self):
        self.treatises()
        self.save()
        records(self.root)
        render_article(self.root,self.root/"out",self.work)
        self.assertIn("sguzman/articles/tree/",(self.root/"out/articles/example/index.html").read_text())

    def test_treatises_path_escape(self):
        self.treatises()
        self.work["source"]["files"][0]["source_name"] = "../example.md"
        self.save()
        with self.assertRaisesRegex(ValueError,"Invalid Treatises source filename"):
            records(self.root)

    def test_treatises_unapproved_snapshot(self):
        self.treatises()
        self.work["source"]["commit"] = "b"*40
        self.save()
        with self.assertRaisesRegex(ValueError,"Unapproved Treatises snapshot"):
            records(self.root)

    def test_treatises_generated_markdown(self):
        self.treatises()
        self.work["source"]["files"][0]["source_name"] = "output/example.md"
        self.save()
        records(self.root)

    def test_treatises_org_source_link(self):
        self.treatises()
        p = self.pkg / "legacy/example.org"
        p.write_text("* Example\\n\\nOriginal Org-mode source.")
        self.work["source"]["files"].append({"name":"example.org","source_name":"example.org",
            "git_blob_sha":blob_sha(p)})
        self.save()
        records(self.root)
        render_article(self.root,self.root/"out",self.work)
        page = (self.root/"out/articles/example/index.html").read_text()
        self.assertIn("Original Org-mode source", page)
        self.assertIn("blob/c264c26cdfbeb55fbaa230ab47a3875710cee183/data/done/example/example.org", page)

    def test_treatises_org_path_escape(self):
        self.treatises()
        p = self.pkg / "legacy/example.org"
        p.write_text("Org source")
        self.work["source"]["files"].append({"name":"example.org","source_name":"../example.org",
            "git_blob_sha":blob_sha(p)})
        self.save()
        with self.assertRaisesRegex(ValueError,"Invalid Treatises source filename"):
            records(self.root)

    def test_treatises_tex_source_link(self):
        self.treatises()
        p = self.pkg / "legacy/index.tex"
        p.write_text(r"\\section{Example} Original LaTeX source.")
        self.work["source"]["files"].append({"name":"index.tex","source_name":"src/index.tex",
            "git_blob_sha":blob_sha(p)})
        self.save()
        records(self.root)
        render_article(self.root,self.root/"out",self.work)
        page = (self.root/"out/articles/example/index.html").read_text()
        self.assertIn("Original LaTeX source", page)
        self.assertIn("blob/c264c26cdfbeb55fbaa230ab47a3875710cee183/data/done/example/src/index.tex", page)

    def test_treatises_tex_path_escape(self):
        self.treatises()
        p = self.pkg / "legacy/index.tex"
        p.write_text("LaTeX source")
        self.work["source"]["files"].append({"name":"index.tex","source_name":"../index.tex",
            "git_blob_sha":blob_sha(p)})
        self.save()
        with self.assertRaisesRegex(ValueError,"Invalid Treatises source filename"):
            records(self.root)

    def test_native_render(self):
        self.native()
        self.save()
        records(self.root)
        render_article(self.root,self.root/"out",self.work)
        page = (self.root/"out/articles/example/index.html").read_text()
        self.assertIn("Original Noetica research",page)
        self.assertIn("No verified findings.",page)
        self.assertIn("Normalized headings.",page)
        self.assertNotIn("Pinned legacy source",page)
        self.assertNotIn("Inherited revision history",page)

    def test_native_missing_ledger(self):
        self.native()
        (self.pkg/"current/EVIDENCE.md").unlink()
        self.save()
        with self.assertRaisesRegex(ValueError,"Empty native evidence ledger"):
            records(self.root)

    def test_native_paused_queue(self):
        self.native()
        self.queue("paused")
        self.save()
        with self.assertRaisesRegex(ValueError,"Native research not active"):
            records(self.root)

    def test_native_wrong_work_id(self):
        self.native()
        self.queue("drafting","ART-0002")
        self.save()
        with self.assertRaisesRegex(ValueError,"Native queue/work mismatch"):
            records(self.root)

    def test_native_missing_queue(self):
        self.native()
        (self.root/"research/queue.json").write_text('{"schema_version":1,"items":[]}')
        self.save()
        with self.assertRaisesRegex(ValueError,"Missing native research queue entry"):
            records(self.root)

    def test_native_reject_import(self):
        self.native()
        self.work["source"]["repository"] = "private/example"
        self.save()
        with self.assertRaisesRegex(ValueError,"Unexpected native provenance fields"):
            records(self.root)

    def test_native_no_inherited_files(self):
        self.native()
        (self.pkg/"legacy").mkdir()
        self.save()
        with self.assertRaisesRegex(ValueError,"Native work cannot claim inherited"):
            records(self.root)

    def test_native_no_outline_publication(self):
        self.native()
        self.work["stage"] = "outline"
        self.save()
        with self.assertRaisesRegex(ValueError,"Native article not ready"):
            records(self.root)

    def test_editable_control_characters(self):
        self.editable()
        self.save()
        body = self.pkg / "current/main.md"
        for bad in (b"\x0c", b"\x0d", b"\x00"):
            body.write_bytes(b"# Example\n\nFormula " + bad + b" text.\n")
            with self.assertRaisesRegex(ValueError, "Unexpected control byte"):
                records(self.root)

    def test_editable_placeholder_rejected(self):
        self.editable()
        self.save()
        body = self.pkg / "current/main.md"
        for content in ("", "   ", "undefined\n\nClaim review", "null\n"):
            body.write_text(content)
            with self.assertRaisesRegex(ValueError, "Empty or placeholder editable body"):
                records(self.root)

    def test_editable_crlf_and_tab(self):
        self.editable()
        self.save()
        (self.pkg / "current/main.md").write_bytes(b"# Example\r\n\r\nText\tvalue.\r\n")
        records(self.root)

if __name__ == "__main__":
    unittest.main()
