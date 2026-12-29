"""Collect hardware notices from the same revision as a held design."""
import hashlib,json
from .inventory import ROOT,D,RECEIPTS,leads,receipt,read,put
from .acquire import notice_path,NOTICE,P,request
from .review import assess,hardware_scope
from .git_tree import obtain
from .cycle import write_log
from boards.ingestion.proposals.working import source_map
from boards.definitions.working import update_inputs,save
from boards.ingestion.sources.working import verify
from kicad_agents.work_queue import queue_lock


def expand(v,index):
    key=v['key']
    cfg=ROOT/'config/part_details'/v['proposed_id']
    meta=read(cfg/'working.yaml')
    source=cfg/'original'
    manifest=source/'source_manifest.yaml'
    m=read(manifest)
    verify(source,m)
    if (meta['project_git_ref']!=v['revision_sha'] or m['upstream_commit']!=v['revision_sha']
        or 'catalogue_expansion' in meta):
        raise ValueError('Existing board or source drift')
    board=ROOT/'parts'/cfg.name
    copy=board/'oomp_normalized/original'
    if board.exists():
        if (set(board.iterdir())!={copy.parent} or set(copy.parent.iterdir())!={copy}
            or (copy/manifest.name).read_bytes()!=manifest.read_bytes()):
            raise ValueError('Existing build or changed mirror')
        verify(copy,m)
    packet=D/'packets'/(key+'.json')
    record=json.loads(packet.read_bytes())
    if record['repository']!=v['repository'] or record['revision_sha']!=v['revision_sha']:raise ValueError('Pin drift')
    repo,rev=v['repository'],v['revision_sha']
    dest=D/'licence_trees'/(key+'.json')
    if not dest.exists():
        obtain(repo,rev,dest,put,notice_path,lambda _:False)
    tree=json.loads(dest.read_bytes())
    if (tree['repo'],tree['commit'])!=(repo,rev):raise ValueError('Incorrect notice tree')
    previous=D/'recovery'/key/'notice'
    for p in [manifest,cfg/'working.yaml',packet,RECEIPTS/packet.name]:
        saved=previous/p.parent.name/p.name
        if not saved.exists():put(saved,p.read_bytes())
    files=record['notices']
    additional={}
    for name,(blob,_) in sorted(tree['files'].items()):
        if not notice_path(name) or NOTICE.fullmatch(P(name).name) or name in files:continue
        cache=D/'licence_notices'/blob
        raw=cache.read_bytes() if cache.exists() else request(f'https://raw.githubusercontent.com/{repo}/{rev}/{name}',262144)
        if not raw or hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()!=blob:
            raise ValueError('Incorrect notice blob')
        put(cache,raw)
        digest=hashlib.sha256(raw).hexdigest()
        record['source_files'].append(dict(path=name,size=len(raw),git_blob_sha=blob,sha256=digest))
        files.append(name)
        additional[name]=(raw,digest)
    mapping=source_map(record)
    for name,(raw,digest) in additional.items():
        local,url=mapping[name]
        f=source/local
        if f.exists() and f.read_bytes()!=raw:raise ValueError('Conflicting notice')
        put(f,raw)
        if local not in meta['source']['files']:meta['source']['files'].append(local)
        if not any(a['path']==local for a in m['files']):
            m['files'].append(dict(path=local,source_url=url,sha256=digest))
    verify(source,m)
    if board.exists():
        for local in [mapping[name][0] for name in additional]:
            f=copy/local
            if f.exists() and f.read_bytes()!=(source/local).read_bytes():raise ValueError('Mirror conflict')
            put(f,(source/local).read_bytes())
        verify(copy,m)
        save(copy/manifest.name,m)
    save(manifest,m)
    update_inputs(cfg/'working.yaml',dict(source=meta['source']))
    put(packet,record)
    fresh=dict(v,decision='awaiting licence and identity review',notices=files)
    fresh.pop('error')
    reason=assess(fresh,index,activate=True)
    write_log('sources.jsonl',dict(stage='notice supplement',key=key,files=files,reason=reason))
    print(v['rank'],reason or 'local analysis',len(files),flush=True)


def run(vendor='freetronics'):
    if vendor not in ('freetronics','electroniccats'):raise ValueError('Unreviewed supplement scope')
    index=json.loads((D/'baseline.json').read_bytes())
    pending=[]
    for row in leads():
        v=receipt(row)
        if not v.get('proposed_id'):continue
        if v.get('decision')=='local analysis' or row['batch']==1:
            for identity in json.loads((D/'identity'/(v['key']+'.json')).read_bytes())['identities']:
                index.setdefault(identity,[v['proposed_id']])
        elif (v.get('decision')=='hold' and v['repository'].lower().startswith(vendor+'/')
              and v.get('error') in ('Licence restrictions need review','Review missing or multiple licence signals','Check scope of software licence for board files')):
            if vendor=='electroniccats':
                orig=ROOT/'config/part_details'/v['proposed_id']/'original/upstream'
                if not any(hardware_scope(v['repository'],f.read_text('utf-8-sig',errors='replace')) for f in orig.glob('*README*')):continue
            pending.append(v)
    for v in pending:
        try:expand(v,index)
        except Exception as e:
            write_log('sources.jsonl',dict(stage='notice supplement',key=v['key'],error=str(e)))
            print(v['rank'],str(e)[:120],flush=True)


if __name__=='__main__':
    import sys
    with queue_lock(D/'acquisition',wait=True):run(*sys.argv[1:])

