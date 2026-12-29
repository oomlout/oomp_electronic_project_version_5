"""List legacy library names at the pinned sheet revisions. No conversion or edits."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import PurePosixPath as P
import hashlib
import re
from urllib.parse import quote

import requests

from boards.functional_blocks.catalogue.ledger.working import put
from boards.ingestion.collect.catalogue import ROOT, SITE, D, load, tree, require, relative
from boards.ingestion.collect.fetch import blob_id

BASE=ROOT/'data_not_in_git/legacy_symbols'


def requirements(row):
    repo,rev=row['repo'],row['revision']
    name=str(relative(row['path']).with_suffix('.sch'))
    require(re.fullmatch(r'[\w.-]+/[\w.-]+',repo) and re.fullmatch(r'[0-9a-f]{40}',rev),'Invalid pin')
    blob,size=tree(repo,rev)[name]
    require(re.fullmatch('[0-9a-f]{40}',blob),'Invalid blob')
    saved=BASE/'requests'/(row['key']+'.json')
    result=dict(key=row['key'],repo=repo,revision=rev,path=name,blob=blob)
    try:
        cache=BASE/'sheets'/blob
        source=next((p for p in (cache,SITE/'blobs'/blob,D/'scope_review/cached_symbols'/blob) if p.is_file()),None)
        if source:
            data=source.read_bytes()
        else:
            with requests.get(f'https://raw.githubusercontent.com/{repo}/{rev}/{quote(name)}',
                              stream=True,timeout=(6,20),allow_redirects=False) as resp:
                require(resp.status_code==200,f'HTTP {resp.status_code}')
                data=resp.raw.read(16_000_001,decode_content=True)
        require(len(data)<=16_000_000 and blob_id(data)==blob and size in (None,len(data)),'Git object mismatch')
        if not source:put(cache,data)
        text=data.decode('utf-8-sig',errors='replace')
        require(text.startswith('EESchema Schematic File Version'),'Unsupported sheet header')
        used=sorted(set(re.findall(r'(?m)^\$Comp[ \t]*\r?\nL[ \t]+(\S+)[ \t]+',text)))
        require(len(re.findall(r'(?m)^\$Comp\s*$',text))==len(re.findall(r'(?m)^\$Comp[ \t]*\r?\nL[ \t]+(\S+)[ \t]+',text)),'Incomplete symbol list')
        result.update(used=used,sha256=hashlib.sha256(data).hexdigest(),version=text.splitlines()[0],
                      children=len(re.findall(r'(?m)^\$Sheet\s*$',text)),
                      libraries=re.findall(r'(?m)^LIBS:([^\r\n]+)',text))
    except Exception as exc:
        result.update(error=str(exc)[:220])
    put(saved,result)
    return result


def read_all():
    records=[x for x in load(SITE/'ledger.json').values() if x.get('repair_group')=='Legacy symbol cache']
    groups={}
    for r in records:
        n=str(P(r['path']).with_suffix('.sch'))
        blob=tree(r['repo'],r['revision'])[n][0]
        groups.setdefault(blob,[]).append(r)
    def group(items):
        return [requirements(r) for r in items]
    with ThreadPoolExecutor(max_workers=3) as pool:
        entries=[entry for batch in pool.map(group,groups.values()) for entry in batch]
    counts=Counter(n for x in entries for n in {ident.partition(':')[0] for ident in x.get('used',[]) if ':' in ident})
    report=dict(count=len(entries),errors=[x for x in entries if 'error' in x],libraries=dict(counts.most_common()))
    put(BASE/'requirements.json',report)
    print(len(entries),'root sheets, errors',len(report['errors']),counts.most_common(16))


if __name__=='__main__':
    read_all()
