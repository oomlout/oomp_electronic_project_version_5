from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from boards.ingestion.expansion.sync import trigger,SCRIPT


def test_sync():
    with TemporaryDirectory() as tmp:
        root=Path(tmp)
        (root/".git").mkdir()
        (root/SCRIPT).touch()
        records=[dict(id=str(i),status='complete',integrated=True,verified=True) for i in range(500)]
        events=[]
        def send(rows,active=False):
            return trigger(root,root/'receipts',rows,check=lambda _:active,run=lambda path: events.append(path) or 0)
        with patch.object(Path,'is_file',return_value=True):
            assert send(records[:249]+[dict(records[249],status='review'),records[1]])=='below threshold'
            assert send(records[:250],True)=='deferred while sync busy'
            assert not events
            assert send(records[:250])=='synced'
            assert send(records[:499])=='already synced'
            assert send(records)=='synced'
            assert len(events)==2


if __name__=='__main__':
    test_sync()
