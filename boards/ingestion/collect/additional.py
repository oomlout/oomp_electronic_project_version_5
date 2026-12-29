"""Resume the frozen candidate list and check further layouts at the same commits."""
from pathlib import Path
from tempfile import TemporaryDirectory
from time import monotonic
import re

from .catalogue import SITE,D,tree,P,load,require,family,relative
from .transfer import process,event,utc
from .fetch import Reader,prepare,pair
from .working import snapshot,PILOT


def order(v):
    # Prefer the upstream latest directory and higher explicit version numbers.
    name=P(v['path']).with_suffix('').as_posix().lower()
    versions=re.findall(r'(?:^|[-_ ./])(?:rev(?:ision)?|[rv]|batch)[-_. ]*(\d+(?:[._]\d+)*|[a-z]\d*)(?=\b|[_/])',name)
    def number(t):
        if t[0].isdigit():return tuple(map(int,re.split('[._]',t)))
        return (ord(t[0])-96,int(t[1:] or 0))
    return ('latest' in name,'older hardware' not in name,tuple(map(number,versions)),-v['rank'])


def groups(rows):
    by_family={}
    for v in rows:
        key=family(v['repository'],P(v['path']).with_suffix('')) or v['key']
        by_family.setdefault(key,[]).append(v)
    for group in by_family.values():
        yield from sorted(group,key=order,reverse=True)


def repair(reason):
    reason=reason.lower()
    if 'cache' in reason or '.lib' in reason:return 'Locate the exact upstream symbol cache or a proven identical project revision'
    if 'pair' in reason or 'basename' in reason:return 'Confirm matching PCB and schematic paths at this commit'
    if 'binary' in reason or 'non-eagle' in reason:return 'Obtain an upstream XML Eagle or KiCad source pair'
    if 'hierarch' in reason or 'sheet' in reason:return 'Review child sheet paths and format support'
    if 'family' in reason or 'identity' in reason or 'catalogue' in reason or 'collision' in reason:
        return 'Compare revisions and public IDs before admitting another design'
    if 'http' in reason or 'timeout' in reason:return 'Check upstream at this pin and retry once service recovers'
    if 'budget' in reason or 'size' in reason or 'too large' in reason:return 'Review source packet size and dependency set'
    return 'Review pinned paths, source integrity and local dependencies'


def decision(v,old,index,reader):
    repo=v['repository']
    rank=v['rank']
    result=dict(key=v['key'],rank=rank,owner=repo.split('/')[0],repo=repo,path=v['path'],
                revision=v['revision_sha'],started=utc(),lane=v.get('lane','ranked'),source_pass=True)
    start=monotonic()
    downloads,hits=reader.downloads,reader.hits
    def assess():
        rows=tree(repo,v['revision_sha'])
        path=relative(v['path'])
        require(str(path) in rows and (not v.get('blob') or rows[str(path)][0]==v['blob']),'Tree mismatch')
        design=str(path.with_suffix(''))
        origin='origin:'+repo.lower()+'/'+design.lower()
        pcb=path if path.suffix=='.brd' else path.with_suffix('.kicad_pcb')
        blob=rows.get(str(pcb),[None])[0]
        f=family(repo,design)
        for key in (origin, 'blob:'+blob if blob else None):
            if key in index:
                result.update(status='duplicate',reason=key,existing=index[key])
                return
        if re.search(r'(?i)(?:^|/)(?:\$savepcb|_?auto.?save[^/]*|backup\d*)\.(?:kicad_pcb|brd)$|/(?:gerbers|manufacturing_resources)/',str(path)):
            result.update(status='excluded',reason='Editor backup or fabrication output')
            return
        identity=D/'identity'/(v['key']+'.json')
        if old and identity.is_file():
            proof=load(identity)
            require(proof['key']==v['key'],'Identity receipt mismatch')
            for k in proof.get('identities',[]):
                if k.startswith('pcb:') and k in index:
                    result.update(status='duplicate',reason=k,existing=index[k])
                    return
        if f in index:
            other=index[f]
            result.update(existing=other)
            source=index.get('design:'+other,'')
            if source and (order(v)[:3]!=order({'path':source+'.kicad_pcb','rank':0})[:3] or
                            P(source).parent==path.parent or 'folder/' in f):
                result.update(status='duplicate',reason='revision '+f)
            else:
                result.update(status='deferred',reason='Ambiguous revision family '+f)
            return
        if old:
            reason=old['reason']
            if reason.startswith(('Binary or non-Eagle','No embedded electrical footprints')):
                result.update(status='excluded',reason=reason)
                return
            if not reason.startswith(('Conflicting staged identity','No authored project file','Needs source acquisition')):
                result.update(status='deferred',reason=reason)
                if old.get('id'):result['id']=old['id']
                return
        if re.search(r'(?i)(?:^|/)(?:[^/]*older hardware revisions|hardware_history|[^/]*_hardware_history|backup|old|archive)/',str(path)):
            result.update(status='deferred',reason='Archived revision family requires current source comparison')
            return
        _,_,_,legacy=pair(v,rows)
        if legacy and str(pcb.with_name(pcb.stem+'-cache.lib')) not in rows and any(n.endswith('.lib') for n in rows):
            raise ValueError('Missing pinned legacy symbol cache '+pcb.stem+'-cache.lib')
        with TemporaryDirectory(dir=SITE) as tmp:
            base=Path(tmp)
            raw,path=prepare(v,base,reader)
            result['acquisition_seconds']=round(monotonic()-start,3)
            process(raw,index,result,base,path)
    try:
        assess()
    except Exception as e:
        if (SITE/'transactions'/(v['key']+'.json')).exists():raise
        reason=f'{type(e).__name__} {e}'[:430]
        result.update(status='excluded' if 'Binary or non-Eagle' in reason else 'deferred',reason=reason)
    if result['status']=='deferred':result['action']=repair(result['reason'])
    elapsed=round(monotonic()-start,3)
    result.update(downloads=reader.downloads-downloads,reused=reader.hits-hits)
    if result['downloads'] or result['reused']:result.setdefault('acquisition_seconds',elapsed)
    result.update(seconds=round(elapsed-result.get('acquisition_seconds',0)+(old or {}).get('seconds',0),3),utc=utc())
    return result


def run(rows,ledger,index):
    require(all(ledger[rows[i-1]['key']]['status']=='ingested' for i in PILOT),'Check pilot before expansion')
    require(all(r['key'] in ledger for r in rows if r.get('lane')!='siblings'),'Run staged first')
    for k,b in list(index.items()):
        if k.startswith('origin:'):index['design:'+b]=k[7:].split('/',2)[2]
    reader=Reader()
    count=0
    for v in groups(rows):
        previous=ledger.get(v['key'])
        if previous and (previous['status']!='deferred' or previous.get('source_pass')):continue
        if (SITE/'stop').exists():break
        row=decision(v,previous,index,reader)
        if row['status']=='ingested':
            index['design:'+row['id']]=str(P(row['path']).with_suffix(''))
        event(row)
        ledger[row['key']]=row
        print(row['utc'],row['rank'],row['status'],row.get('id',''),row.get('reason','')[:140],flush=True)
        count+=1
        if count%25==0:snapshot(ledger,len(rows),'remaining')
    snapshot(ledger,len(rows),'remaining')
