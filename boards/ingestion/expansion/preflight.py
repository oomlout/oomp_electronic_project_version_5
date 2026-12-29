"""Lead review of an explicit set of locally verified boards, before any live write."""
from pathlib import Path
import argparse,json,shutil
from .inventory import D,ROOT,LIVE,all_rows,receipt,read,put
from .cycle import status,signature,clock
from .handoff import registries,relative,digest,sha,apply,assert_idle
from .checks import check_module_links
from boards.definitions.working import identifier
from boards.ingestion.sources.working import verify
from boards.definitions.sources.working import checksum
from kicad_agents.work_queue import queue_lock


from .notice_review import reviewed_notice


def inspect(v):
    key=v['key']
    k=v['proposed_id']
    row=status(v)
    if row.get('status')!='verified locally' or row.get('id')!=k or row.get('issues'):
        raise ValueError('Unverified '+key)
    evidence=D/'proof'/(key+'.json')
    record=json.loads(evidence.read_bytes())
    if record['check']['issues'] or record['check']['board']!=k or signature(v)!=record['files']:
        raise ValueError('Stale verification '+key)
    identity=json.loads((D/'identity'/evidence.name).read_bytes())
    if (identity['board']!=k or identity['key']!=key or identity['conflicts'] or
        identity['reason']):
        raise ValueError('Review scope or identity '+key)
    results=json.loads((D/'mcp_checks.json').read_bytes())
    pages=json.loads((D/'pages.json').read_bytes())
    board=ROOT/'parts'/k
    cfg=ROOT/'config/part_details'/k
    meta=read(cfg/'working.yaml')
    published=read(board/'working.yaml')
    source=read(cfg/'original/source_manifest.yaml')
    from .checks import reviewed_credit
    credit=reviewed_credit(source,cfg/'original')
    if not reviewed_notice(key,source,credit,(board/'README.md').read_text('utf8')):
        raise ValueError('Conflicting or missing design credit '+key)
    if (identifier(meta)!=k or published['id']!=k or any(published.get(name)!=item for name,item in meta.items())
        or meta['catalogue_expansion']['key']!=key or source['upstream_commit']!=v['revision_sha']):
        raise ValueError('Project metadata disagreement '+key)
    n=board/'oomp_normalized'
    for folder in [cfg/'original',n/'original']:verify(folder,source)
    links=check_module_links(board)
    text=(board/'README.md').read_text(encoding='utf8')
    notices={p['path']:p['sha256'] for p in source['files'] if p['path'].startswith('upstream/')}
    if meta.get('hardware_intake') or not notices or any(f['restricted'] for f in identity['sources']):
        from .public_hardware import provenance
        intake=provenance(v,source,identity['sources'])
        if not notices and not any(meta.get(x) for x in ('hardware_intake','hardware_evidence')):
            raise ValueError('Missing public hardware or embedded notice evidence '+key)
        if meta.get('hardware_intake') and any(meta['hardware_intake'].get(k)!=value for k,value in intake.items()):
            raise ValueError('Changed intake evidence '+key)
        if intake['restriction_flags'] and 'possible use restrictions' not in text:
            raise ValueError('Missing upstream warning '+key)
    if (notices!={f['file']:f['sha256'] for f in identity['sources']}
            or not all(Path(name).name in text for name in notices)
            or v['revision_sha'] not in text or v['repository'].lower() not in text.lower()):
        raise ValueError('Source notice review '+key)
    file=n/'analysis/functional_blocks.yaml'
    doc=json.loads(file.read_bytes())
    short=doc['short']
    lookup=results[short]
    if (doc['issues'] or not doc['terminal_count'] or short!=row['short'] or short not in pages['boards']
            or lookup['project']!=k or lookup['checksum']!=checksum(file) or lookup['status']!='proposed'):
        raise ValueError('Check functional and model review '+key)
    state=board/'data_not_in_git'
    if not json.loads((state/'published_sha256.json').read_bytes()).get('render_pending'):
        raise ValueError('Render pending state '+key)
    transfer={p:h for p,h in record['files'].items() if not p.startswith('expansion/')}
    for p in [board/'working.yaml',state/'published_sha256.json',state/'linked.json']:
        transfer[p.relative_to(ROOT).as_posix()]=checksum(p)
    for p in transfer:
        if not (p.startswith(('parts/'+k+'/','config/part_details/'+k+'/')) and
                relative(p,ROOT).is_file() and not (LIVE/p).exists()):
            raise ValueError('Unowned transfer path '+p)
    return doc,transfer,dict(key=key,id=k,short=short,repository=v['repository'],revision=v['revision_sha'],
               notices=notices,proof=checksum(evidence),links=links,terminals=doc['terminal_count'])


def prepare(rows):
    records=[]
    documents=[]
    files={}
    for v in rows:
        doc,copy,review=inspect(v)
        if files.keys()&copy.keys():raise ValueError('Board overlap')
        files.update(copy)
        documents.append(doc)
        records.append(review)
        print('Preflight',v['rank'],v['key'],len(copy),flush=True)
    registry=registries(ROOT,LIVE,documents)
    size=sum((ROOT/name).stat().st_size for name in files)
    if size*2+8*2**30>shutil.disk_usage(ROOT).free:raise ValueError('Storage reserve')
    return dict(boards=records,files=files,bytes=size,registry={n:dict(old=p,new=sha(data)) for n,(p,data) in registry.items()}),registry


def review(ranks):
    rows=all_rows()
    selected=[receipt(rows[i-1]) for i in ranks]
    if [v['rank'] for v in selected]!=ranks:raise ValueError('Rank drift')
    proposal,_=prepare(selected)
    proposal['ranks']=ranks
    put(D/'maintenance/preflight.json',proposal)
    print('Review',len(proposal['boards']),'projects',len(proposal['files']),'files',proposal['bytes'],'bytes')



def register(reviewed):
    """Install only a previously inspected set. Completion requires independent live checks."""
    directory=D/'maintenance'
    decision=json.loads(reviewed.read_bytes())
    ranks=decision['ranks']
    if not 1<=len(ranks)<=25 or not all(type(i)==int and i>=1 for i in ranks):
        raise ValueError('Review a single batch at a time')
    assert_idle(LIVE)
    from .handoff import code
    if code(ROOT,LIVE,json.loads((directory/'sources.json').read_bytes())):
        raise ValueError('Lead must install reviewed source changes first')
    rows=all_rows()
    chosen=[receipt(rows[i-1]) for i in ranks]
    proposal,registry=prepare(chosen)
    if [v['rank'] for v in chosen]!=ranks or decision['boards']!=proposal['boards']:
        raise ValueError('Scope decisions no longer agree')
    if not all(decision['basis'].get(r['key'],'').strip() for r in proposal['boards']):
        raise ValueError('Missing source and attribution review')
    site=directory/'registrations'/checksum(reviewed)
    if site.exists():raise ValueError('Review prior registration before retry')
    if proposal['bytes']>512*2**20:raise ValueError('Split large transfer to limit memory')
    entries={}
    for name,expected in proposal['files'].items():
        src=relative(name,ROOT)
        dst=relative(name,LIVE)
        if digest(dst) is not None:raise ValueError('Existing path '+name)
        data=src.read_bytes()
        if sha(data)!=expected:raise ValueError('Source changed '+name)
        entries[name]=(None,data)
    # The full set is checked before changing a single file. Save the
    # definitions last. A stopped transfer can be replayed from its journal.
    config={k:v for k,v in entries.items() if k.startswith('config/') and k.endswith('/working.yaml')}
    for name in config:del entries[name]
    entries.update(registry)
    entries.update(config)
    put(site/'request.json',decision)
    apply(entries,LIVE,site/'transaction',staged=proposal['files'])
    for item in proposal['boards']:
        k=item['id']
        definition=LIVE/'config/part_details'/k
        manifest=read(definition/'original/source_manifest.yaml')
        verify(definition/'original',manifest)
        verify(LIVE/'parts'/k/'oomp_normalized/original',manifest)
    put(site/'pending_live_validation.json',dict(utc=clock(),boards=proposal['boards']))
    print('Installed for live verification',len(proposal['boards']))

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('ranks',nargs='*',type=int)
    parser.add_argument('--reviewed',type=Path)
    args=parser.parse_args()
    with queue_lock(D/'maintenance'):
        if args.reviewed and not args.ranks:
            register(args.reviewed)
        elif args.ranks and not args.reviewed:
            review(args.ranks)
        else:parser.error('Choose ranks for a dry run or one reviewed transfer manifest')

