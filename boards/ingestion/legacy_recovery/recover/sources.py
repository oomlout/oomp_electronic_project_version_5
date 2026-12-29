"""Retrieve only the source bytes needed to check candidate caches against copper."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import PurePosixPath as P
import re
from urllib.parse import quote
import requests

from boards.ingestion.collect.catalogue import ROOT, SITE, D, tree, relative, require, load
from boards.ingestion.collect.fetch import blob_id
from ..universal.index import BASE,OUT,sha,put

WORK=BASE/'recovery'


def queue():
    assessments=load(BASE/'coverage.json')['boards']
    labels={'same pinned repository':0,'stock':1,'with vendor':2,'exact identifier elsewhere':3}
    missing={x['key']:x for x in load(OUT/'leads.json')['boards']}
    for x in assessments:
        x['priority']=labels.get(missing.get(x['key'],x)['status'],4)
    return sorted(assessments,key=lambda x:x['priority'])


def get(x):
    repo,rev,key=x['repo'],x['revision'],x['key']
    require(re.fullmatch(r'[\w.-]+/[\w.-]+',repo) and re.fullmatch('[a-f0-9]{40}',rev)
            and re.fullmatch('[a-f0-9]{12}',key),'Unsafe identity')
    rows=tree(repo,rev)
    sheet=relative(x['path'])
    meta=load(BASE/'requests'/(key+'.json'))
    require(all(x[k]==meta[k] for k in ('key','repo','revision','path')),'Mismatched request')
    record=dict(repo=repo,revision=rev,key=key,files={})
    for ext in ['.sch','.kicad_pcb','.pro','.kicad_pro']:
        n=str(sheet.with_suffix(ext))
        if ext=='.kicad_pro' and n not in rows:continue
        blob,size=rows[n]
        require(re.fullmatch('[a-f0-9]{40}',blob),'Unsafe Git object')
        url=f'https://raw.githubusercontent.com/{repo}/{rev}/{quote(n)}'
        dest=WORK/'objects'/blob
        src=next((p for p in (dest,BASE/'sheets'/blob,SITE/'blobs'/blob,D/'scope_review/cached_symbols'/blob) if p.is_file()),None)
        budget=48_000_000
        if src:
            raw=src.read_bytes()
        else:
            with requests.get(url,stream=True,timeout=(8,25),allow_redirects=False) as r:
                require(r.status_code==200,f'HTTP {r.status_code} {n}')
                raw=r.raw.read(budget+1,decode_content=True)
        require((raw or ext=='.pro') and len(raw)<=budget and size in (None,len(raw)) and blob_id(raw)==blob,'Invalid Git object '+n)
        if not raw:record['warning']='Empty upstream project settings. Diagnostic checks only.'
        if ext=='.sch':require(sha(raw)==meta['sha256'],'Original sheet changed')
        if not dest.exists():put(dest,raw)
        record['files'][ext]=dict(path=n,sha256=sha(raw),blob=blob,url=url)
    put(WORK/'sources'/(key+'.json'),record)
    return key


def safe_get(x):
    try:return get(x)
    except Exception as exc:
        print(x['key'],str(exc)[:160],flush=True)
        return None


if __name__=='__main__':
    todo=[x for x in queue() if x['priority']<4]
    with ThreadPoolExecutor(max_workers=3) as pool:
        ok=0
        for i,key in enumerate(pool.map(safe_get,todo),1):
            ok+=bool(key)
            if i%25==0 or i==len(todo):print(i,ok,'verified',flush=True)
