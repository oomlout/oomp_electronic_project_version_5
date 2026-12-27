import json

import pytest
import action_run_normalized_eagle as pipeline


@pytest.mark.parametrize("fmt", ["eagle","kicad"])
def test_full_pass_reuses_only_identical_conversions(tmp_path, monkeypatch, fmt):
    board = tmp_path / "board"
    converted = board / "oomp_normalized/original_converted"
    converted.mkdir(parents=True)
    for filename in ("working.kicad_pcb","working.kicad_sch","working.kicad_pro"):
        (converted/filename).write_bytes(b"preserved")
    files = pipeline.inventory(converted)
    inputs = dict(format=fmt,files=files if fmt=="kicad" else {"working.brd":"x","working.sch":"y"})
    ledger = board/"data_not_in_git/published_sha256.json"
    ledger.parent.mkdir()
    ledger.write_text(json.dumps(dict(original_converted=files,conversion_inputs=inputs)))
    monkeypatch.setattr(pipeline,"convert_sources",lambda *_: "reconvert")
    copy = pipeline.stage_conversion(board,tmp_path/"run",inputs)
    assert pipeline.inventory(copy)==files and copy!=converted
    assert pipeline.stage_conversion(board,tmp_path/"run2",dict(inputs,files={}))=="reconvert"
    (converted/"working.kicad_pcb").write_bytes(b"edited")
    assert pipeline.stage_conversion(board,tmp_path/"run3",inputs)=="reconvert"
    assert (copy/"working.kicad_pcb").read_bytes()==b"preserved"
    assert (converted/"working.kicad_pcb").read_bytes()==b"edited"
