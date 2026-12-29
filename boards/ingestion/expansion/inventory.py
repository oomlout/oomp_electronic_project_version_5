"""Stable order and duplicate gates for primary, reserve, repair and sibling layouts."""
import hashlib
import json
import re
from pathlib import PurePosixPath as P
from .acquire import D, LIVE, ROOT, RECEIPTS, read, put
from boards.ingestion.proposals.shortlist import make_row,identity,SKIP
from boards.definitions.sources.working import checksum

def leads():
    file=ROOT/'plan.json'
    if checksum(file)!=json.loads((D/'snapshot.json').read_bytes())['sha256']:
        raise ValueError('Plan checksum mismatch')
    plan=json.loads(file.read_bytes())
    rows=list(plan['queue'])
    for name in ['alternates','holds']:
        first=rows[-1]['batch']+1
        for i,v in enumerate(plan[name]):
            rows.append(dict(v,batch=first+i//25,rank=len(rows)+1,lane=name))
    if len(rows)!=len({v['key'] for v in rows}):
        raise ValueError('Duplicate inventory key')
    return rows

def siblings():
    rows=leads()
    seen={identity(v['repository'],v['path']) for v in rows}
    revisions={(v['repository'].lower(),v['revision_sha']) for v in rows}
    first=rows[-1]['batch']+1
    extra=[]
    for path in sorted((D/'trees').glob('*/*/*.json')):
        t=json.loads(path.read_bytes())
        repo=t['repo']
        if (repo.lower(),t['commit']) not in revisions: continue
        for name in sorted(t['layouts']):
            key=identity(repo,name)
            if key in seen or SKIP.search(repo+'/'+name):continue
            seen.add(key)
            sheet=P(name).with_suffix('.sch' if name.endswith('.brd') else '.kicad_sch')
            extra.append(make_row(repo,name,t['commit'],t['files'][name][0],sheet=str(sheet) if str(sheet) in t['files'] else '',
                     lane='siblings',group='Additional designs',rank=len(rows)+len(extra)+1,batch=first+len(extra)//25))
    return extra

def all_rows():
    """Once enumerated, sibling ranks must never shift during recovery or live checks."""
    rows=leads()
    file=D/'siblings.json'
    if not file.exists():return rows
    stamp=json.loads((D/'siblings.snapshot.json').read_bytes())
    if checksum(file)!=stamp['sha256'] or checksum(ROOT/'plan.json')!=stamp['plan']:
        raise ValueError('Additional design inventory changed')
    extra=json.loads(file.read_bytes())
    if len(extra)!=stamp['count']:raise ValueError('Sibling count changed')
    check_rows(rows,extra)
    return rows+extra


def check_rows(rows,extra):
    known={(v['repository'].lower(),v['revision_sha']) for v in rows}
    keys={v['key'] for v in rows}
    unique={identity(v['repository'],v['path']) for v in rows}
    for i,v in enumerate(extra):
        repo=v['repository']
        revision=v['revision_sha']
        target=identity(repo,v['path'])
        if (v['rank']!=len(rows)+1+i or v['batch']!=rows[-1]['batch']+1+i//25
                or v.get('lane')!='siblings' or v['key'] in keys or target in unique
                or (repo.lower(),revision) not in known or not re.fullmatch('[a-f0-9]{40}',v['blob'])
                or make_row(repo,v['path'],revision)['key']!=v['key']):
            raise ValueError('Unexpected additional design '+v['path'])
        unique.add(target)
        keys.add(v['key'])


def freeze_siblings():
    rows=leads()
    path=D/'siblings.json'
    stamp=D/'siblings.snapshot.json'
    if not stamp.exists():
        data=siblings()
        check_rows(rows,data)
        if path.exists() and json.loads(path.read_bytes())!=data:
            raise ValueError('Review existing sibling inventory before sealing')
        if not path.exists():put(path,data)
        put(stamp,dict(count=len(data),sha256=checksum(path),plan=checksum(ROOT/'plan.json')))
    return all_rows()


def receipt(v):
    file=RECEIPTS/(v['key']+'.json')
    return json.loads(file.read_bytes()) if file.exists() else v

def identities(manifest):
    repo=manifest['upstream_repository'].lower().rstrip('/').removeprefix('https://github.com/').removesuffix('.git')
    stem=manifest['upstream_design'].lower()
    yield 'origin:'+repo+'/'+stem
    for f in manifest['files']:
        if f['path'].lower().endswith(('.brd','.kicad_pcb')):
            yield 'pcb:'+f['sha256']
    name=P(stem).name
    family=re.sub(r'(?i)([ _.-]+(?:v(?:er(?:sion)?)?|r(?:ev(?:ision)?)?)[ _.-]*\d+(?:[._-]\d+)*[a-z]?)+$','',name)
    if family not in ('pcb','hardware','main','working','board','project','design',''):
        yield 'family:'+repo+'/'+family

def index_live():
    index={}
    files=sorted((LIVE/'config/part_details').glob('*/original/source_manifest.yaml'))
    for f in files:
        m=read(f)
        k=f.parents[1].name
        for item in identities(m):index.setdefault(item,[]).append(k)
        index['id:'+k]=[k]
        index['short:'+hashlib.md5(k.encode(),usedforsecurity=False).hexdigest()[:6]]=[k]
    if len(files)<1883: raise ValueError('Incomplete live manifest inventory '+str(len(files)))
    saved=D/'baseline.json'
    if saved.is_file():
        previous=json.loads(saved.read_bytes())
        if previous!=index:raise ValueError('Live identity set changed. Keep the original frozen baseline.')
    else:
        put(saved,index)
    return index

if __name__=='__main__':
    from collections import Counter
    print(Counter(v.get('lane','ranked') for v in leads()),flush=True)
    print(len(index_live()),'identity rules',flush=True)
    print(len(siblings()),'other paths')
