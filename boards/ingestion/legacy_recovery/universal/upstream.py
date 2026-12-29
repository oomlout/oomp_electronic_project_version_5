"""Fetch immutable library leads only. No cloning or recovery output."""
from concurrent.futures import ThreadPoolExecutor
import re
from pathlib import PurePosixPath as P
from urllib.parse import quote,unquote
import requests
from .index import OUT,BASE,load,put,sha,require
from ..download import relative
from boards.ingestion.collect.fetch import blob_id


def parse(url):
    m=re.fullmatch(r'https://github.com/([\w.-]+/[\w.-]+)/blob/([0-9a-f]{40})/(.+)',url)
    require(m,'Unpinned link '+url)
    repo,rev,path=m.groups()
    return repo,rev,str(relative(unquote(path)))


def fetch(item):
    repo,pin,name=item
    url=f'https://raw.githubusercontent.com/{repo}/{pin}/{quote(name)}'
    record=dict(repo=repo,pin=pin,name=name,url=url)
    try:
        require(re.fullmatch(r'[\w.-]+/[\w.-]+',repo) and re.fullmatch('[a-f0-9]{40}',pin),'Bad pin')
        relative(name)
        require(name.endswith(('.lib','.kicad_sym','.gitmodules','sym-lib-table')),'Unexpected external file')
        path=OUT/'downloads'/sha(url.encode())
        if path.exists():
            data=path.read_bytes()
        else:
            with requests.get(url,timeout=(6,18),allow_redirects=False,stream=True)as r:
                require(r.status_code==200,str(r.status_code))
                data=r.raw.read(8_388_609,decode_content=True)
            require(0<len(data)<=8_388_608,'Review size')
            put(path,data)
        record.update(path=path.name,sha256=sha(data))
    except Exception as exc:record.update(error=str(exc)[:180])
    return record


def collect():
    requested=load(BASE/'coverage.json')['boards']
    projects={x['repo'].lower():x['revision'] for x in requested if x.get('missing')}
    todo=set()
    for query,links in load(OUT/'github_search.json').items():
        for i,url in enumerate(links):
            repo,pin,path=parse(url)
            if not path.lower().endswith(('.lib','.kicad_sym')):continue
            if i<2 or repo.lower() in projects:
                todo.add((repo,pin,path))
                if repo.lower() in projects:todo.add((repo,projects[repo.lower()],path))
    for x in requested:
        if x.get('missing') and any(y.startswith(('synkie_symbols:','Eurorack_Synth:','Device_Additional:',
                    'LandBoards_Conns:','RespiraWorks','74lvc:','monerohw:','qomu-board:','TinyTendo:','stmbl:','touch:')) for y in x['missing']):
            for n in ['.gitmodules',str(P(x['path']).parent/'sym-lib-table')]:
                todo.add((x['repo'],x['revision'],n))
    expected={}
    if (OUT/'rusefi-source.json').exists():
        src=load(OUT/'rusefi-source.json')
        tree=load(OUT/'rusefi-tree.json')
        require(tree['sha']==src['pin'] and any(x['path']=='kicad-libraries' and x['sha']==src['pin']
                 and x['type']=='commit' for x in src['tree']),'Submodule revision mismatch')
        for entry in tree['tree']:
            if entry['type']=='blob' and entry['path'].endswith('.lib'):
                key=('rusefi/kicad-libraries',src['pin'],entry['path'])
                expected[key]=entry['sha']
                todo.add(key)
    with ThreadPoolExecutor(max_workers=3) as pool:
        output=list(pool.map(fetch,sorted(todo)))
    for item in output:
        key=(item['repo'],item['pin'],item['name'])
        if key in expected and 'path' in item:
            require(blob_id((OUT/'downloads'/item['path']).read_bytes())==expected[key],'Submodule hash mismatch')
            item['blob']=expected[key]
    put(OUT/'upstream.json',output)
    print('Files',sum('path' in r for r in output),'checked paths',len(output))


if __name__=='__main__':
    collect()
