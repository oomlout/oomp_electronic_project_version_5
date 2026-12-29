"""Offline checks for source-only transfer, recovery and pin validation."""
import json
from unittest.mock import patch
import pytest

from boards.ingestion.collect import transfer, working, fetch, catalogue, additional


def sample(tmp_path,monkeypatch):
    live=tmp_path.resolve()/'live'
    site=live/'intake'
    (live/catalogue.CONFIG).mkdir(parents=True)
    site.mkdir()
    for module in [transfer,working,fetch,catalogue,additional]:
        monkeypatch.setattr(module,'ROOT',live,raising=False)
        monkeypatch.setattr(module,'SITE',site)
    for name,record in [('initial',{'ids':[]}),('baseline',{})]:
        (site/(name+'.json')).write_text(json.dumps(record))
    v=dict(repository='Example/ABC',revision_sha='a'*40,path='pcb/ABC.kicad_pcb',project='ABC',
           batch=1,key='abc123aaa123',rank=1)
    files={'pcb/ABC.kicad_pcb':b'(kicad_pcb (version 1))',
           'pcb/ABC.kicad_sch':b'(kicad_sch (sheet (property "Sheetfile" "sub/child.kicad_sch")))',
           'pcb/sub/child.kicad_sch':b'(kicad_sch (version 1))',
           'pcb/ABC.kicad_pro':b'{}','LICENSE':b'All rights reserved'}
    rows={n:(fetch.blob_id(b),len(b)) for n,b in files.items()}
    for m in [fetch,catalogue,additional]:
        monkeypatch.setattr(m,'tree',lambda *_:rows)
    base=tmp_path.resolve()/'scratch'
    class Reader:
        downloads=hits=0
        def fetch(self,repo,rev,name,*args):return files[name]
    a,path=fetch.prepare(v,base,Reader())
    return a,base,path,dict(key=v['key'],rank=1,revision=v['revision_sha']),rows


def test_transfer_recovery_and_drift(tmp_path,monkeypatch):
    a,base,path,row,_=sample(tmp_path,monkeypatch)
    assert not (base/'parts').exists()
    with patch.object(transfer,'live_proof',side_effect=InterruptedError), pytest.raises(InterruptedError):
        transfer.process(a,{},row,base,path)
    # The rename succeeded but the final journal record was never written.
    ledger,index=working.restore()
    saved=ledger[a['key']]
    assert saved['recovered'] and saved['status']=='ingested'
    cfg=working.ROOT/catalogue.CONFIG/saved['id']
    assert {p.name for p in cfg.iterdir()}=={'original','working.yaml'}
    assert catalogue.read(cfg/'working.yaml')['hardware_intake']['restriction_flags']
    assert not (working.ROOT/'parts').exists()
    assert working.restore()[0][a['key']]['id']==saved['id']
    duplicate=additional.decision(a,None,index,fetch.Reader())
    assert duplicate['status']=='duplicate' and duplicate['downloads']==0
    (cfg/'original/working.kicad_pcb').write_bytes(b'tampered')
    with pytest.raises(ValueError,match='hash mismatch'):transfer.live_proof(saved)


def test_reject_before_rename(tmp_path,monkeypatch):
    a,base,path,row,rows=sample(tmp_path,monkeypatch)
    rows['LICENSE']=('b'*40,rows['LICENSE'][1])
    with pytest.raises(ValueError,match='Wrong Git blob'):
        transfer.process(a,{},row,base,path)
    assert not list((working.ROOT/catalogue.CONFIG).iterdir())
    assert not (working.SITE/'transactions').exists()


def test_versions_and_folders():
    f=catalogue.family
    assert f('A/B','foo_Rev_M1')==f('a/b','foo_Rev_M')
    assert f('A/B','a/latest/board-latest')==f('a/b','a/r7/board')
    assert f('A/B','a/latest/board-latest')!=f('a/b','b/latest/board-latest')
    paths=['x/r1/board','x/r9/board','x/latest/board-latest']
    rows=[dict(path=p+'.kicad_pcb',key=str(i),rank=i,repository='A/B') for i,p in enumerate(paths)]
    assert list(additional.groups(rows))==rows[::-1]


def test_no_cache_path_traversal(tmp_path,monkeypatch):
    monkeypatch.setattr(fetch,'SITE',tmp_path)
    with pytest.raises(ValueError,match='Unsafe source'):
        fetch.Reader().fetch('A/B','a'*40,'../foo',None,None,512)


def test_distinct_connector_evidence():
    from boards.ingestion.collect.finish import category
    a='pcb/34p-adapter-a/adapter'
    b='pcb/34p-adapter-b/adapter'
    assert catalogue.family('Modos-Labs/Glider',a)!=catalogue.family('Modos-Labs/Glider',b)
    assert catalogue.family('Unrelated/Repo',a)==catalogue.family('Unrelated/Repo',b)
    assert category('HTTP 404 at pcb/test-cache.lib')=='Legacy symbol cache'
    assert category('Ambiguous revision family')=='Revision or identity'
