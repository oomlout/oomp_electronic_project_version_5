import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import pymupdf
import pytest
import yaml

from boards.ingestion.legacy.export import working


COMMIT = "a" * 40
SHEET = '''EESchema Schematic File Version 2
$Comp
L Demo U1
U 1 1 12345678
F 0 "U1" H 0 0 50 0000 C CNN
$EndComp
$EndSCHEMATC
'''
LIBRARY = '''EESchema-LIBRARY Version 2.3
DEF Demo U 0 40 Y Y 1 F N
DRAW
X IN 1 0 0 100 R 50 50 1 1 I
ENDDRAW
ENDDEF
'''
XML = b'''<export><design><tool>Fixture 1</tool><sheet number="1" name="/"/></design>
<components><comp ref="U1"><libsource lib="" part="Demo"/></comp></components>
<libparts><libpart lib="" part="Demo"><pins><pin num="1" name="IN"/></pins></libpart></libparts>
<nets><net name="DATA"><node ref="U1" pin="1"/></net></nets></export>'''


@pytest.fixture
def inputs(tmp_path):
    original = tmp_path / "original"
    (original / "legacy").mkdir(parents=True)
    files = {"legacy/Board.sch": SHEET.encode(), "legacy/Board.pro": b"project",
             "legacy/Board-cache.lib": LIBRARY.encode(), "working.kicad_pcb": b"board"}
    rows = []
    for name, data in files.items():
        (original / name).write_bytes(data)
        row = {"path": name, "sha256": hashlib.sha256(data).hexdigest()}
        if name.endswith(".sch"):
            row.update(role="root", symbol_records=1, sheet_references=0)
        rows.append(row)
    (original / "source_manifest.yaml").write_text(
        yaml.safe_dump({"upstream_commit": COMMIT, "files": rows}), encoding="utf-8")
    return original


def rewrite(inputs, name, data):
    (inputs / name).write_bytes(data)
    path = inputs / "source_manifest.yaml"
    manifest = yaml.safe_load(path.read_text(encoding="utf-8"))
    for row in manifest["files"]:
        if row["path"] == name:
            row["sha256"] = hashlib.sha256(data).hexdigest()
    path.write_text(yaml.safe_dump(manifest), encoding="utf-8")


def mock_cli(monkeypatch, *, xml=XML, callback=None):
    def run(cmd, **kwargs):
        out = Path(cmd[cmd.index("-o") + 1])
        if "netlist" in cmd:
            out.write_bytes(xml)
        else:
            with pymupdf.open() as doc:
                doc.new_page()
                doc.save(out)
            if callback:
                callback()
        return SimpleNamespace(returncode=0, stdout=b"", stderr=b"")
    monkeypatch.setattr(working.subprocess, "run", run)


def test_export_is_scratch_only_and_reports_unknown_annotations(inputs, tmp_path, monkeypatch):
    before = {p.relative_to(inputs): p.read_bytes() for p in inputs.rglob("*") if p.is_file()}
    mock_cli(monkeypatch)
    dest = tmp_path / "scratch"
    receipt = working.export(inputs, dest, expected_commit=COMMIT, cli="fixture")
    assert receipt["source_type"] == "legacy_eeschema"
    assert receipt["receipt_commit_verified"] is True
    assert receipt["annotations_available"] is False
    assert receipt["placements_available"] is False
    assert (dest / "netlist.xml").read_bytes() == XML
    assert json.loads((dest / "receipt.json").read_text())["outputs"]["netlist.xml"] == hashlib.sha256(XML).hexdigest()
    assert before == {p.relative_to(inputs): p.read_bytes() for p in inputs.rglob("*") if p.is_file()}


def test_rejects_source_hash_and_commit_changes(inputs, tmp_path):
    (inputs / "legacy/Board.sch").write_text("altered")
    with pytest.raises(ValueError, match="hash mismatch"):
        working.inspect(inputs)
    with pytest.raises(ValueError, match="commit differs"):
        working.inspect(inputs, expected_commit="b" * 40)


@pytest.mark.parametrize("suffix, message", [
    ("\n$Sheet\n$EndSheet\n", "Child sheets"),
    ("\n$Comp\nL Demo U1\nU 1 1 87654321\nF 0 \"U1\" H 0 0 50 0000 C CNN\n$EndComp\n", "Repeated"),
])
def test_rejects_unhandled_hierarchy_or_repeated_references(inputs, suffix, message):
    rewrite(inputs, "legacy/Board.sch", (SHEET + suffix).encode())
    with pytest.raises(ValueError, match=message):
        working.inspect(inputs)


def test_rejects_missing_or_ambiguous_cached_symbol(inputs):
    rewrite(inputs, "legacy/Board-cache.lib", (LIBRARY + LIBRARY).encode())
    with pytest.raises(ValueError, match="ambiguous"):
        working.inspect(inputs)
    rewrite(inputs, "legacy/Board-cache.lib", LIBRARY.replace("DEF Demo", "DEF Other").encode())
    with pytest.raises(ValueError, match="Missing"):
        working.inspect(inputs)


def test_rejects_unsafe_or_duplicate_manifest_paths(inputs):
    path = inputs / "source_manifest.yaml"
    manifest = yaml.safe_load(path.read_text(encoding="utf-8"))
    manifest["files"].append({"path": "../outside", "sha256": "0" * 64})
    path.write_text(yaml.safe_dump(manifest), encoding="utf-8")
    with pytest.raises(ValueError, match="Unsafe"):
        working.inspect(inputs)


def test_rejects_duplicate_path_and_missing_cache(inputs):
    path = inputs / "source_manifest.yaml"
    manifest = yaml.safe_load(path.read_text(encoding="utf-8"))
    manifest["files"].append(dict(manifest["files"][0]))
    path.write_text(yaml.safe_dump(manifest), encoding="utf-8")
    with pytest.raises(ValueError, match="Duplicate"):
        working.inspect(inputs)
    manifest["files"].pop()
    manifest["files"] = [row for row in manifest["files"] if not row["path"].endswith("-cache.lib")]
    path.write_text(yaml.safe_dump(manifest), encoding="utf-8")
    with pytest.raises(ValueError, match="Missing same-name project or cache"):
        working.inspect(inputs)


def test_rejects_multi_unit_symbol(inputs):
    rewrite(inputs, "legacy/Board.sch", SHEET.replace("U 1 1 12345678", "U 2 1 12345678").encode())
    with pytest.raises(ValueError, match="multi-unit"):
        working.inspect(inputs)


def test_rejects_changed_pin_map_and_does_not_publish(inputs, tmp_path, monkeypatch):
    mock_cli(monkeypatch, xml=XML.replace(b'name="IN"', b'name="OTHER"'))
    with pytest.raises(ValueError, match="pin map differs"):
        working.export(inputs, tmp_path / "scratch", cli="fixture")
    assert not (tmp_path / "scratch").exists()


def test_rejects_source_change_during_export(inputs, tmp_path, monkeypatch):
    mock_cli(monkeypatch, callback=lambda: (inputs / "legacy/Board.sch").write_text("edited"))
    with pytest.raises(ValueError, match="hash mismatch"):
        working.export(inputs, tmp_path / "scratch", cli="fixture")
    assert not (tmp_path / "scratch").exists()


def test_existing_destination_is_never_overwritten(inputs, tmp_path, monkeypatch):
    dest = tmp_path / "scratch"
    dest.mkdir()
    (dest / "keep").write_text("keep")
    mock_cli(monkeypatch)
    with pytest.raises(ValueError, match="Destination must be new"):
        working.export(inputs, dest, cli="fixture")
    assert (dest / "keep").read_text() == "keep"


def test_cache_alias_resolves_without_changing_original_symbol_names(inputs, tmp_path, monkeypatch):
    rewrite(inputs, "legacy/Board.sch", SHEET.replace("L Demo U1", "L Alias U1").encode())
    rewrite(inputs, "legacy/Board-cache.lib", LIBRARY.replace("DRAW", "ALIAS Alias\nDRAW").encode())
    mock_cli(monkeypatch, xml=XML.replace(b'part="Demo"', b'part="Alias"'))
    working.export(inputs, tmp_path / "scratch", cli="fixture")
    assert (tmp_path / "scratch/netlist.xml").is_file()


@pytest.mark.parametrize("xml, message", [
    (XML.replace(b"<nets>", b"<missing>").replace(b"</nets>", b"</missing>"), "no nets section"),
    (XML.replace(b'pin="1"', b'pin="2"'), "absent from cache"),
    (XML.replace(b'<node ref="U1" pin="1"/>', b'<node ref="U1" pin="1"/><node ref="U1" pin="1"/>'), "repeated exported terminal"),
])
def test_rejects_invalid_netlist_membership(inputs, tmp_path, monkeypatch, xml, message):
    mock_cli(monkeypatch, xml=xml)
    with pytest.raises(ValueError, match=message):
        working.export(inputs, tmp_path / "scratch", cli="fixture")
    assert not (tmp_path / "scratch").exists()


def test_cli_requires_commit_and_prints_receipt(monkeypatch, capsys):
    with pytest.raises(SystemExit):
        working.main(["original", "scratch"])
    monkeypatch.setattr(working, "export", lambda original, destination, **kwargs: {
        "original": original, "destination": destination, "expected_commit": kwargs["expected_commit"]})
    working.main(["original", "scratch", "--expected-commit", COMMIT])
    receipt = json.loads(capsys.readouterr().out)
    assert receipt == {"original": "original", "destination": "scratch", "expected_commit": COMMIT}
