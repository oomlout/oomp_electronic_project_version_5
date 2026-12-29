"""Intake tests use only local temporary source trees."""
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from boards.ingestion.source_check import working as check


class Intake(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.key = "oomp_project_github_demo_board"
        self.cfg = self.root / "config/part_details" / self.key
        self.original = self.cfg / "original"
        self.original.mkdir(parents=True)
        self.files = {
            "working.kicad_pcb": b"(kicad_pcb (version 1))",
            "working.kicad_sch": b'(kicad_sch (sheet (property "Sheetfile" "sub/a.kicad_sch")))',
            "sub/a.kicad_sch": b"(kicad_sch (version 1))",
        }

    def save(self, fmt="kicad", legacy=False):
        repo = "https://github.com/demo/board"
        revision = "1"*40
        records = []
        for path, data in self.files.items():
            target = self.original / path
            target.parent.mkdir(exist_ok=True)
            target.write_bytes(data)
            records.append(dict(path=path, sha256=sha256(data).hexdigest()))
        meta = {f"taxonomy_{i}": name for i,name in enumerate(self.key.split("_"), 1)}
        meta.update(project_github_url=repo, project_git_ref=revision, project_file_path="board",
                    source=dict(folder="original", format=fmt, files=list(self.files)))
        manifest = dict(upstream_commit=revision, upstream_repository=repo+".git", upstream_design="board",
                        format=fmt, legacy_sheet=legacy, files=records)
        (self.cfg / "working.yaml").write_text(json.dumps(meta))
        (self.original / "source_manifest.yaml").write_text(json.dumps(manifest))

    def test_nested_sheet_and_read_only(self):
        self.save()
        def snapshot():
            return {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        before = snapshot()
        self.assertEqual(check.inspect(self.root, self.key)["files"], 3)
        self.assertEqual(before, snapshot())
        (self.original / "sub/a.kicad_sch").write_bytes(b"tampered")
        with self.assertRaisesRegex(ValueError, "hash mismatch"):
            check.inspect(self.root, self.key)

    def test_child_must_be_in_manifest(self):
        self.save()
        del self.files["sub/a.kicad_sch"]
        self.save()
        with self.assertRaisesRegex(ValueError, "Missing manifest entry"):
            check.inspect(self.root, self.key)

    def test_legacy_needs_cache(self):
        del self.files["sub/a.kicad_sch"]
        del self.files["working.kicad_sch"]
        self.files.update({"working.sch":b"EESchema Schematic File Version 4", "working.pro":b"project"})
        self.save(legacy=True)
        with self.assertRaisesRegex(ValueError, "working-cache.lib"):
            check.inspect(self.root, self.key)

    def test_mixed_batch_keeps_going(self):
        self.files = {name: f"<eagle><drawing><{tag}/></drawing></eagle>".encode()
                      for name,tag in (("working.brd","board"), ("working.sch","schematic"))}
        self.save("eagle")
        output = StringIO()
        with patch.object(check, "ROOT", self.root), redirect_stdout(output):
            self.assertEqual(check.main(["../unsafe", self.key, self.key]), 1)
        self.assertEqual([json.loads(line)["status"] for line in output.getvalue().splitlines()],
                         ["needs_review", "check_passed"])
        self.files["working.brd"] = self.files["working.sch"]
        self.save("eagle")
        with self.assertRaisesRegex(ValueError, "Eagle board"):
            check.inspect(self.root, self.key)

    def test_different_revision(self):
        self.save()
        p = self.cfg / "working.yaml"
        p.write_text(p.read_text().replace("1"*40, "2"*40))
        with self.assertRaisesRegex(ValueError, "commit"):
            check.inspect(self.root, self.key)
