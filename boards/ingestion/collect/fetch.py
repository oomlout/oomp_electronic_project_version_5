"""Selective pinned downloads. Cache by Git object so siblings can share dependencies."""
from urllib.parse import quote
from concurrent.futures import ThreadPoolExecutor
from threading import local
import hashlib
import json
import re
import time
import requests

from boards.definitions.working import update_inputs
from boards.functional_blocks.catalogue.ledger.working import put
from boards.ingestion.proposals.working import stage, size_limit, LIMIT, auxiliary_placeholder
from boards.ingestion.expansion.public_hardware import provenance
from kicad_agents.project_git_action import referenced_sheets
from .catalogue import SITE, CONFIG, ROOT, STAGE, P, require, read, load, checked, relative, tree, folder_key


def blob_id(raw):
    return hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()


class Reader:
    def __init__(self):
        self.sessions=local()
        self.pool=ThreadPoolExecutor(max_workers=3)
        self.reuse=load(SITE/'reuse.json') if (SITE/'reuse.json').exists() else {}
        self.downloads=0
        self.hits=0

    @property
    def client(self):
        if not hasattr(self.sessions,'client'):
            self.sessions.client=requests.Session()
            self.sessions.client.headers['User-Agent']='oomp-source-intake'
        return self.sessions.client

    def required(self,repo,rev,rows,names):
        """Overlap a single board's independent required reads. One staging writer."""
        futures={}
        budget=4*LIMIT
        for name in names:
            sha,size=rows[name]
            if not size or size>min(size_limit(name),budget) or sha in futures:continue
            budget-=size
            futures[sha]=self.pool.submit(self.fetch,repo,rev,name,sha,size,size)
        try:
            return {k:f.result() for k,f in futures.items()}
        finally:
            for f in futures.values():
                if not f.cancel():f.exception()

    def fetch(self,repo,rev,name,blob,size,limit):
        relative(name)
        require(re.fullmatch(r'[\w.-]+/[\w.-]+',repo) and re.fullmatch('[a-f0-9]{40}',rev),'Bad pin')
        require(blob is None or re.fullmatch('[a-f0-9]{40}',blob),'Bad blob')
        require(limit>0 and (size is None or size<=limit),'Source too large '+name)
        path=SITE/'blobs'/(blob or hashlib.sha256((repo+rev+name).encode()).hexdigest())
        if blob and blob in self.reuse:
            p=checked(STAGE,self.reuse[blob].replace('\\','/'))
            if p.is_file() and p.resolve()==p and p.stat().st_size<=limit:
                raw=p.read_bytes()
                if blob_id(raw)==blob:
                    self.hits+=1
                    return raw
        if path.is_file():
            require(path.resolve()==path and path.stat().st_size<=limit,'Unsafe cached blob')
            raw=path.read_bytes()
            self.hits+=1
        else:
            url=f'https://raw.githubusercontent.com/{repo}/{rev}/{quote(name)}'
            for i in range(2):
                try:
                    with self.client.get(url,stream=True,allow_redirects=False,timeout=(5,18)) as response:
                        if response.status_code in (429,502,503,504) and not i:
                            time.sleep(1)
                            continue
                        require(response.status_code==200,f'HTTP {response.status_code} at {name}')
                        raw=response.raw.read(limit+1,decode_content=True)
                        self.downloads+=1
                        break
                except requests.RequestException:
                    if i:raise
                    time.sleep(.5)
        require(len(raw)<=limit and (raw or auxiliary_placeholder(name)) and (size is None or size==len(raw)),
                'Check file size '+name)
        require(not raw.startswith(b'version https://git-lfs.github.com/spec/'),'Git LFS pointer '+name)
        require(not blob or blob_id(raw)==blob,'Git object mismatch '+name)
        if not path.exists():put(path,raw)
        return raw


def pair(v,rows):
    hit=relative(v['path'])
    require(str(hit) in rows and (not v.get('blob') or v['blob']==rows[str(hit)][0]),'Unverified hit')
    pcb=hit if hit.suffix=='.brd' else hit.with_suffix('.kicad_pcb')
    eagle=pcb.suffix=='.brd'
    legacy=not eagle and str(pcb.with_suffix('.kicad_sch')) not in rows
    sch=pcb.with_suffix('.sch' if eagle or legacy else '.kicad_sch')
    pro=pcb.with_suffix('.pro' if legacy else '.kicad_pro')
    require(str(pcb) in rows and str(sch) in rows,'Missing matching PCB and schematic pair')
    if legacy:require(str(pro) in rows,'Missing legacy project file')
    return pcb,sch,pro if not eagle and str(pro) in rows else None,legacy


def documents(rows,root):
    parents={root,*root.parents}
    for name in rows:
        p=P(name)
        if (p.parent in parents and re.fullmatch(r'((?:_rewrite_)?readme|licen[cs]e|copying|notice)(\.(txt|md|rst|markdown))?',p.name,re.I)
            or re.fullmatch(r'licen[cs]e/(?:Changes|Contrib|License_TAPR|License_CC_BY-SA)\.txt|licen[cs]e[_-]hardware(?:\.(?:txt|md))?',name,re.I)):
            yield name


def packet(v,cache,reader,*,recovery=None):
    repo,rev=v['repository'],v['revision_sha']
    rows=tree(repo,rev)
    pcb,sch,pro,legacy=pair(v,rows)
    root=pcb.parent
    sources={}
    pending={}
    def fetch(path,optional_cache=False):
        name=str(path)
        relative(name)
        if name in sources:return (cache/name).read_bytes()
        require(len(sources)<64 and name.casefold() not in {n.casefold() for n in sources},'File count or case conflict')
        require(name in rows or optional_cache,'Missing pinned dependency '+name)
        blob,size=rows.get(name,(None,None))
        budget=min(size_limit(name),4*LIMIT-sum(f['size'] for f in sources.values()))
        data=pending.pop(blob,None)
        if data is None:data=reader.fetch(repo,rev,name,blob,size,budget)
        require(len(data)<=budget,'Source size limit '+name)
        target=checked(cache,name)
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(data)
        sources[name]=dict(path=name,git_blob_sha=blob,size=len(data),sha256=hashlib.sha256(data).hexdigest())
        return data
    extra=[]
    deps=[]
    libraries={}
    metadata={}
    if recovery:
        require(legacy and recovery['key']==v['key'],'Invalid recovery input')
        metadata['symbol_recovery']=recovery
    elif legacy:
        lib=fetch(pcb.with_name(pcb.stem+'-cache.lib'),True)
        require(lib.startswith(b'EESchema-LIBRARY Version '),'Missing legacy symbol cache')
    if not legacy and pcb.suffix!='.brd' and hasattr(reader,'required'):
        pending=reader.required(repo,rev,rows,[str(n) for n in (sch,pro,pcb) if n])
    sheet=fetch(sch)
    if legacy:
        require(b'$Sheet' not in sheet and re.search(rb'(?m)^Sheet[ \t]+1[ \t]+1[ \t]*\r?$',sheet),
                'Review legacy sheet hierarchy')
        if hasattr(reader,'required'):
            pending=reader.required(repo,rev,rows,[str(pcb),str(pro)])
        fetch(pro)
        if str(pcb.with_suffix('.kicad_pro')) in rows:json.loads(fetch(pcb.with_suffix('.kicad_pro')))
    elif pcb.suffix=='.brd':
        require(b'<eagle' in sheet[:4096],'Binary or non-Eagle schematic')
    else:
        if pro:json.loads(fetch(pro))
        children=referenced_sheets(cache/sch,supply=lambda f:fetch(f.relative_to(cache).as_posix()))
        extra=[f.relative_to(cache).as_posix() for f in children]
    layout=fetch(pcb)
    if pcb.suffix=='.brd':
        require(b'<eagle' in layout[:4096],'Binary or non-Eagle BRD')
    elif not legacy:
        tables={}
        for name in rows:
            p=P(name)
            if p.parent==root and (p.name in ('fp-lib-table','sym-lib-table') or p.suffix in ('.kicad_sym','.kicad_dru')):
                deps.append(name)
                data=fetch(name)
                if p.name.endswith('lib-table'):tables[name]=data
            elif p.parent.parent==root and p.parent.suffix=='.pretty' and p.suffix=='.kicad_mod' and p.stem.encode() in layout:
                deps.append(name)
                fetch(name)
        if tables:
            from boards.ingestion.local_libraries.working import resolve
            try:
                for name,data in tables.items():
                    require(not re.search(rb'(?i)(?:https?|file|git)://|\\\\|[a-z]:[/\\]',data),'Nonlocal index')
                    if b'../' in data:
                        libraries[P(name).name]=resolve(rows,root,P(name).name,data)
            except ValueError:
                from boards.ingestion.expansion.embedded import inspect
                metadata['embedded']=inspect(layout,[sheet,*[fetch(f) for f in extra]],tables)
                libraries={}
            for spec in libraries.values():
                for member in spec['paths']:fetch(member)
    notices=list(documents(rows,root))
    for n in notices:fetch(n)
    from .catalogue import adapter_key
    title=v['project']
    code=adapter_key(repo,pcb.with_suffix(''))
    if code:
        metadata['adapter_code']=code
        title=code.replace('_',' ')
    if title.lower() in ('pcb','main','board','hardware','working','project','design','default'):
        title=repo.split('/')[1]
    if folder_key(pcb.with_suffix('')) and re.fullmatch('[a-z][a-z0-9_-]+',root.parent.name):
        title=metadata['distinct_folder']=root.parent.name.replace('-','_')
    return dict(repository=repo,revision_sha=rev,project=title,legacy_sheet=legacy,pcb_path=str(pcb),
            schematic_path=str(sch),project_path=str(pro) if pro else None,extra_sheets=extra,
            dependencies=deps,local_libraries=libraries,notices=notices,source_files=list(sources.values()),
            pcb_sha256=sources[str(pcb)]['sha256'],schematic_sha256=sources[str(sch)]['sha256'],**metadata)


def prepare(v,base,reader,*,recovery=None):
    data=packet(v,base/'raw',reader,recovery=recovery)
    path=SITE/('recovered_packets' if recovery else 'packets')/(v['key']+'.json')
    put(path,data)
    _,board=stage(data,base/'raw',base,live=ROOT,definition_only=True)
    cfg=base/CONFIG/board
    m=read(cfg/'original/source_manifest.yaml')
    notices=[]
    for f in m['files']:
        if f['path'].startswith('upstream/'):
            raw=(cfg/'original'/f['path']).read_bytes()
            restricted=bool(re.search(rb'(?i)non.?commercial|no derivatives|all rights reserved|not for resale|proprietary|CC.BY.N[CD]',raw))
            notices.append(dict(file=f['path'],sha256=f['sha256'],restricted=restricted))
    update_inputs(cfg/'working.yaml',dict(catalogue_expansion=dict(key=v['key'],batch=v['batch'],linked_cad=True),
                  hardware_intake=provenance(v,m,notices)))
    return dict(v,proposed_id=board),path
