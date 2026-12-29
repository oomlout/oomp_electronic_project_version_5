"""Fetch pinned .lib, .dcm and attribution files only. Never load upstream code."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path, PurePosixPath as P
from threading import local
from urllib.parse import quote
import hashlib
import re
import time

import requests

from boards.functional_blocks.catalogue.ledger.working import put
from boards.ingestion.collect.catalogue import D, SITE, load, require, relative
from boards.ingestion.collect.fetch import blob_id
from .requirements import BASE

PINS=Path(__file__).with_name('pins.txt')
sessions=local()


def pins():
    for line in PINS.read_text('utf8').splitlines():
        label,repo,pin,folder=line.split()
        require(re.fullmatch(r'[a-z0-9._-]+',label) and re.fullmatch(r'[\w.-]+/[\w.-]+',repo)
                and re.fullmatch('[a-f0-9]{40}',pin),'Invalid library configuration')
        yield label,repo,pin,folder


def selected(name,folder):
    path=P(name)
    if re.fullmatch(r'(?i)(?:licen[cs]e|copying|notice|readme|copyright)(?:[._-].*)?',path.name):
        return path.parent in (P('.'),P(folder))
    if path.suffix.lower() not in ('.lib','.dcm') or path.name.endswith(('-cache.lib','-rescue.lib')):
        return False
    if folder=='**':return True
    if folder=='.':return path.parent in (P('.'),P('obsolete'))
    if folder.endswith('.lib'):return path.with_suffix('.lib')==P(folder)
    return name.startswith(folder)


def members(repo,pin,folder):
    path=BASE/'trees'/(pin+'.json')
    if not path.exists():
        response=requests.get(f'https://api.github.com/repos/{repo}/git/trees/{pin}?recursive=1',timeout=45)
        response.raise_for_status()
        data=response.json()
        put(path,dict(repo=repo,revision=pin,**data))
    data=load(path)
    require(data['repo']==repo and data['revision']==pin,'Wrong repository pin')
    require(not data['truncated'] or folder.endswith('.lib'),'Incomplete upstream tree')
    rows={}
    for item in data['tree']:
        name=item['path']
        if item['mode'] not in ('100644','100755') or not selected(name,folder):continue
        relative(name)
        require(re.fullmatch('[a-f0-9]{40}',item['sha']),'Invalid Git digest')
        rows[name]=item['sha'],item.get('size')
    require(any(n.endswith('.lib') for n in rows),'No selected symbol files')
    return rows


def obtain(repo,pin,name,blob,size):
    url=f'https://raw.githubusercontent.com/{repo}/{pin}/{quote(name)}'
    dest=BASE/'objects'/blob
    try:
        require(size is None or size<=16_000_000,'File too large')
        candidate=next((p for p in [dest,D/'scope_review/cached_symbols'/blob,SITE/'blobs'/blob] if p.is_file()),None)
        if candidate:
            raw=candidate.read_bytes()
        else:
            if not hasattr(sessions,'http'):sessions.http=requests.Session()
            for attempt in range(2):
                try:
                    with sessions.http.get(url,timeout=(8,25),stream=True,allow_redirects=False) as resp:
                        if resp.status_code in (429,502,503,504) and not attempt:
                            time.sleep(2)
                            continue
                        require(resp.status_code==200,'HTTP '+str(resp.status_code))
                        raw=resp.raw.read(16_000_001,decode_content=True)
                        break
                except requests.RequestException:
                    if attempt:raise
                    time.sleep(1)
        require(len(raw)<=16_000_000 and size in (None,len(raw)) and blob_id(raw)==blob,'Wrong Git object')
        if not dest.exists():put(dest,raw)
        return dict(url=url,blob=blob,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    except Exception as exc:
        return dict(url=url,blob=blob,error=str(exc)[:180])


def download():
    errors=[]
    with ThreadPoolExecutor(max_workers=4) as pool:
        for label,repo,pin,folder in pins():
            rows=members(repo,pin,folder)
            pending={}
            for name,(blob,size) in rows.items():
                if blob not in pending:pending[blob]=pool.submit(obtain,repo,pin,name,blob,size)
            files={n:dict(pending[b].result(),url=f'https://raw.githubusercontent.com/{repo}/{pin}/{quote(n)}')
                   for n,(b,_) in rows.items()}
            failures=[n for n,f in files.items() if 'error' in f]
            errors.extend((label,n)for n in failures)
            put(BASE/'manifests'/(label+'.json'),dict(label=label,repo=repo,revision=pin,folder=folder,files=files))
            print(label,len(files),'files',len(failures),'failed',flush=True)
    require(not errors,'Unresolved downloads '+str(errors[:5]))


if __name__=='__main__':
    download()
