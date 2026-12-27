from pathlib import Path
from subprocess import CompletedProcess

import pytest
from boards.ingestion.intake import working
from boards.ingestion.status.working import events


@pytest.mark.parametrize("codes,expected", [
    ([2],2), ([1],1), ([0,1],1), ([0,0,1],1), ([0,0,0],0),
])
def test_import_and_checks_stop_on_first_failure(tmp_path, monkeypatch, codes, expected):
    monkeypatch.setattr(working, "STATE", tmp_path)
    seen = []
    def invoke(args):
        code = codes[len(seen)]
        if not seen and code == 0:
            packet = Path(args[-1])/"demo"
            packet.mkdir(parents=True)
            (packet/"result.yaml").write_text("boards_added: []\n")
        seen.append(args)
        return CompletedProcess(args,code,"","")
    monkeypatch.setattr(working, "invoke",invoke)
    assert working.run_once() == expected
    rows = list(events(tmp_path/"imports.jsonl"))
    assert [r["exit_code"] for r in rows[1:]] == codes
    assert seen[1:] == list(working.CHECKS[:len(codes)-1])


def test_queue_exhaustion_is_distinct_from_error(tmp_path,monkeypatch):
    monkeypatch.setattr(working, "STATE", tmp_path)
    monkeypatch.setattr(working, "invoke", lambda args: CompletedProcess(
        args,1,"","RuntimeError: No unimported TODO repositories remain in the queue\n"))
    assert working.run_once() is None
    assert list(events(tmp_path/"imports.jsonl"))[-1]["stage"] == "exhausted"
