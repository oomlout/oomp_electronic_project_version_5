"""Reconcile installed bytes and handoff with the frozen inventory, without invoking CAD."""
from collections import Counter
from time import monotonic

from boards.ingestion.sources.working import verify
from boards.definitions.working import identifier
from boards.functional_blocks.catalogue.ledger.working import put
from kicad_agents.work_queue import queue_lock
from .catalogue import CONFIG,ROOT,SITE,D,read,checksum,load,require,inventory,identity
from .working import restore,snapshot
from .transfer import utc,authored as source_body
import hashlib


def prior():
    base=load(SITE/'baseline.json')
    for board,(manifest,authored,_) in base.items():
        cfg=ROOT/CONFIG/board
        require(checksum(cfg/'working.yaml')==authored and checksum(cfg/'original/source_manifest.yaml')==manifest,
                'Prior definition drift '+board)
    return len(base)


def additions(ledger):
    seen=set()
    for r in ledger.values():
        if r['status']!='ingested':continue
        cfg=ROOT/CONFIG/r['id']
        manifest=cfg/'original/source_manifest.yaml'
        authored=cfg/'working.yaml'
        # Production appends generated CAD below the immutable authored input.
        require(hashlib.sha256(source_body(cfg)).hexdigest()==r['authored'] and checksum(manifest)==r['manifest'],'Changed definition '+r['id'])
        m=read(manifest)
        if m.get('symbol_recovery'):
            from boards.ingestion.legacy_recovery.production.library import verified
            verified(cfg,m)
        w=read(authored)
        require(m['upstream_commit']==r['revision'] and identifier(w)==r['id'] and w['catalogue_expansion']['key']==r['key']
                and w['catalogue_expansion']['linked_cad'] is True,'Changed project '+r['id'])
        require(len(m['files'])==r['files'] and
                {e['path'] for e in m['files']}==set(w['source']['files']),'Changed manifest '+r['id'])
        verify(cfg/'original',m)
        for k in identity(m)[:2]:
            require(k not in seen,'Repeated origin or board '+k)
            seen.add(k)


def audit():
    start=monotonic()
    rows=inventory()
    ledger,_=restore()
    require(set(ledger)=={v['key'] for v in rows},'Incomplete ledger')
    require(all(ledger[v['key']]['revision']==v['revision_sha'] and ledger[v['key']]['rank']==v['rank']
                and ledger[v['key']]['path']==v['path'] and ledger[v['key']]['repo']==v['repository'] for v in rows),
            'Inventory and decision drift')
    require(all(r.get('action') and r.get('reason') for r in ledger.values() if r['status']=='deferred'),'Missing repair')
    count=prior()
    additions(ledger)
    ok=[ledger[v['key']] for v in rows if ledger[v['key']]['status']=='ingested']
    require({f.stem for f in (SITE/'transactions').glob('*.json')}=={r['key'] for r in ok},'Unreconciled transaction')
    require((SITE/'ready_ids.txt').read_text().splitlines()==[r['id'] for r in ok],'Production list mismatch')
    require(len({r['id'] for r in ok})==len(ok),'Duplicate ID')
    proof=dict(checked=utc(),previous=count,new=len(ok),live=count+len(ok),files=sum(r['files'] for r in ok),
               elapsed=round(monotonic()-start,2),handoff_sha256=checksum(SITE/'ready_ids.txt'),
               lanes={l:Counter(r['status'] for r in ledger.values() if r['lane']==l) for l in sorted({r['lane'] for r in ledger.values()})},
               downloaded=sum(r.get('downloads',0) for r in ledger.values()),reused=sum(r.get('reused',0) for r in ledger.values()))
    put(SITE/'audit.json',proof)
    snapshot(ledger,len(rows),'remaining')
    print(proof,flush=True)


if __name__=='__main__':
    with queue_lock(SITE),queue_lock(D/'supervisor'),queue_lock(D/'maintenance'),queue_lock(D/'acquisition'):
        audit()
