"""Resolve pinned project leads one at a time. Cache immutable tree and blob evidence."""
import argparse
import hashlib
import json
import re
import time
from urllib.error import HTTPError
from pathlib import PurePosixPath as P, Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen,Request
from urllib.parse import quote
from xml.etree import ElementTree

from project_config import ROOT
from boards.ingestion.proposals.working import stage, relative, LIMIT, auxiliary_placeholder, size_limit
from boards.ingestion.proposals.shortlist import SKIP
from boards.definitions.working import read,update_inputs
from boards.functional_blocks.catalogue.ledger.working import put
from kicad_agents.project_git_action import referenced_sheets
from kicad_agents.work_queue import queue_lock

D=ROOT/"expansion"
LIVE=ROOT.parents[1] if ROOT.name=="next_catalogue" and ROOT.parent.name=="data_not_in_git" else ROOT
if not (LIVE/"config/part_details").is_dir() or ROOT == LIVE:
    raise RuntimeError("Acquire only inside the isolated next_catalogue tree")
RECEIPTS=D/"acquired"
FULL=re.compile("[a-f0-9]{40}")
NOTICE=re.compile(r"((?:_rewrite_)?readme|licen[cs]e|copying|notice)(\.(txt|md|rst|markdown))?$",re.I)


def request(url,limit):
    for attempt in range(3):
        try:
            with urlopen(Request(url,headers={'User-Agent':'oomp-project-source-review'}),timeout=35) as r:
                data=r.read(limit+1)
                if 'raw.githubusercontent.com' in url and data.startswith(b'version https://git-lfs.github.com/spec/'):
                    raise ValueError('Git LFS pointer')
                break
        except HTTPError as e:
            if attempt==2: raise
            if e.code in (403,429) and e.headers.get('X-RateLimit-Remaining')=='0':
                delay=int(e.headers['X-RateLimit-Reset'])-time.time()+3
                if not 0<delay<3700: raise
            elif e.code in (429,502,503,504):
                delay=min(120,int(e.headers.get('Retry-After','15')))
            else: raise
            print('GitHub retry in',round(delay),'seconds',flush=True)
            time.sleep(delay)
    if len(data)>limit:
        raise ValueError("Size budget exceeded")
    return data


def notice_path(name):
    return bool(NOTICE.fullmatch(P(name).name) or
        re.fullmatch(r'licen[cs]e[_-]hardware(?:\.(?:txt|md))?',name,re.I) or
        re.fullmatch(r'licen[cs]e/(?:Changes|Contrib|License_TAPR|License_CC_BY-SA)\.txt',name,re.I))


# Repositories with many boards often repeat the very same notice URL and
# library paths. Retain only small, verified responses within this process.
_BLOBS = {}
def pinned_bytes(url, sha, size, limit, local=None, *, allow_empty=False):
    key = (url, sha)
    if local is not None:
        raw = local.read_bytes()
    elif key in _BLOBS:
        raw = _BLOBS[key]
    else:
        raw = request(url, size or limit)
    actual = len(raw)
    if ((not actual and not allow_empty) or actual > limit or (size is not None and actual != size)
            or hashlib.sha1(b'blob '+str(actual).encode()+b'\0'+raw).hexdigest() != sha):
        raise ValueError('Git blob mismatch '+url)
    if local is None and actual <= 128*1024 and key not in _BLOBS:
        if len(_BLOBS) >= 64:
            del _BLOBS[next(iter(_BLOBS))]
        _BLOBS[key] = raw
    return raw


def notice_files(rows, root):
    # Preserve upstream tree order for ancestor notices and deterministic
    # lexical order for the separate hardware licence files.
    parents = {root, *root.parents}
    regular, separate = [], []
    for name in rows:
        if NOTICE.fullmatch(name.rsplit('/',1)[-1]):
            if P(name).parent in parents:
                regular.append(name)
        elif name.lower().startswith(('license','licence')) and notice_path(name):
            separate.append(name)
    return regular + sorted(separate)


def tree(v):
    repo,rev=v['repository'],v['revision_sha']
    if not re.fullmatch(r"[\w.-]+/[\w.-]+",repo) or not FULL.fullmatch(rev):
        raise ValueError("Invalid pin")
    relative(repo)
    dest=D/"trees"/repo/(rev+".json")
    if not dest.is_file() and not __import__('os').environ.get('OOMP_REST_TREES'):
        from .git_tree import obtain
        def include(name):
            return name.lower().endswith(('.brd','.sch','.pro','.kicad_pcb','.kicad_sch',
                '-cache.lib','.kicad_pro','.kicad_dru','.kicad_sym','.kicad_mod','-lib-table')) or notice_path(name)
        return obtain(repo,rev,dest,put,include,lambda n:n.endswith(('.brd','.kicad_pcb')) and not SKIP.search(repo+'/'+n))
    if not dest.is_file():
        data=json.loads(request(f"https://api.github.com/repos/{repo}/git/trees/{rev}?recursive=1",12_000_000))
        if data["truncated"] or data['sha']!=rev:
            raise ValueError("Incomplete tree or unexpected pin")
        rows={f["path"]:[f["sha"],f["size"]] for f in data['tree'] if f['type']=='blob'
              and f['mode'] in ('100644','100755') and (f['path'].lower().endswith(('.brd','.sch','.pro','.kicad_pcb','.kicad_sch',
              '-cache.lib','.kicad_pro','.kicad_dru','.kicad_sym','.kicad_mod','-lib-table')) or notice_path(f['path']))}
        put(dest,dict(repo=repo,commit=rev,files=rows,layouts=[n for n in rows if
            n.endswith(('.brd','.kicad_pcb')) and not SKIP.search(repo+'/'+n)]))
    saved=json.loads(dest.read_bytes())
    # A Windows cache can be shared by alternate GitHub owner casing.
    # Never fold paths inside a Git tree. Require both known commit and blob.
    if saved['commit']!=rev or (saved['repo']!=repo and not (
            repo.isascii() and saved['repo'].isascii() and saved['repo'].lower()==repo.lower()
            and FULL.fullmatch(v.get('blob') or '')
            and saved['files'].get(v['path'],[None])[0]==v['blob'])):
        raise ValueError("Cache identity conflict")
    return saved["files"]


def acquire(v,cache,*,recovery=None):
    rows=tree(v)
    if recovery=='notices':
        from .scope_tree import supplemental
        rows=supplemental(v,rows)
    historical=None
    repo,rev=v['repository'],v['revision_sha']
    url=f'https://raw.githubusercontent.com/{repo}/{rev}/'
    hit=relative(v['path'])
    if str(hit) not in rows:
        raise ValueError('CAD path missing in pinned regular files '+str(hit))
    if v['blob'] and rows[str(hit)][0]!=v['blob']:
        raise ValueError('Search result differs from tree')
    pcb=hit if hit.suffix=='.brd' else hit.with_suffix('.kicad_pcb')
    eagle=pcb.suffix=='.brd'
    sheet=pcb.with_suffix('.sch' if eagle else '.kicad_sch')
    pro=pcb.with_suffix('.kicad_pro')
    legacy=not eagle and str(sheet) not in rows and str(pcb.with_suffix('.sch')) in rows and str(pcb.with_suffix('.pro')) in rows
    if legacy:
        sheet=pcb.with_suffix('.sch')
        pro=pcb.with_suffix('.pro')
    if str(pcb) not in rows or str(sheet) not in rows:
        raise ValueError('Review alternate basenames, legacy sheets or missing CAD pair')
    if not eagle and str(pro) not in rows:
        raise ValueError('No authored project file. Review project settings separately')
    root=pcb.parent
    sources={}
    def fetch(name):
        name=str(name)
        relative(name)
        sha,size=rows[name]
        available=4*LIMIT-sum(f['size'] for f in sources.values() if f['path']!=name)
        limit=min(size_limit(name),available)
        minimum=0 if auxiliary_placeholder(name) else 1
        if (not FULL.fullmatch(sha) or len(sources)>=64 or available<1
                or size is not None and not minimum<=size<=limit):
            raise ValueError('Review file budget '+name)
        if name not in sources and name.lower() in {s.lower() for s in sources}:
            raise ValueError('Case collision in source tree')
        path=cache/name
        try:
            raw=pinned_bytes(url+quote(name),sha,size,limit,path if name in sources else None,
                             allow_empty=auxiliary_placeholder(name))
        except ValueError as exc:
            if str(exc)=='Size budget exceeded':raise ValueError('Review file budget '+name) from exc
            raise
        if size is None:size=len(raw)
        if name not in sources:
            put(path,raw)
            sources[name]=dict(path=name,git_blob_sha=sha,size=size,sha256=hashlib.sha256(raw).hexdigest())
        return raw
    notices=notice_files(rows, root)
    for n in notices:fetch(n)
    sch=fetch(sheet)
    raw=fetch(pcb)
    extra=[]
    dependencies=[]
    local_libraries={}
    embedded=None
    if eagle:
        if b'<eagle' not in raw[:4096] or b'<eagle' not in sch[:4096]:
            raise ValueError('Binary or non-Eagle BRD')
        if ElementTree.fromstring(raw).find('./drawing/board') is None or ElementTree.fromstring(sch).find('./drawing/schematic') is None:
            raise ValueError('Invalid Eagle roots')
    elif legacy:
        if (sch.splitlines()[0] not in (b'EESchema Schematic File Version 2',b'EESchema Schematic File Version 4',b'EESchema Schematic File Version 5')
                or b'$Sheet' in sch or not re.search(rb'(?m)^Sheet[ \t]+1[ \t]+1[ \t]*\r?$',sch)):
            raise ValueError('Review legacy hierarchy or unsupported sheet version')
        fetch(pro)
        modern=pcb.with_suffix('.kicad_pro')
        if str(modern) in rows:
            json.loads(fetch(modern))
        name=str(pcb.with_name(pcb.stem+'-cache.lib'))
        if name in rows:
            lib=fetch(name)
        elif recovery=='historical':
            from .cache_check import check_sources
            lib,historical=check_sources(v)
            if (name!=historical['path'] or len(lib)>LIMIT or len(lib)+sum(f['size'] for f in sources.values())>4*LIMIT
                or any(sources[n]['sha256']!=h for n,h in historical['unchanged'].items())):
                raise ValueError('Historical dependency drift')
            put(cache/name,lib)
            sources[name]=dict(path=name,size=len(lib),sha256=historical['sha256'],evidence='unchanged historical project',commit=historical['commit'])
        else:
            # The earliest tree snapshots omitted .lib entries. Read only the exact
            # cache path on the same pinned commit. Keep its local digest distinct.
            relative(name)
            try:
                lib=request(url+quote(name),LIMIT)
            except HTTPError as failure:
                if failure.code!=404:raise
                raise ValueError('Missing pinned legacy symbol cache '+name) from failure
            if not lib or len(lib)+sum(f['size'] for f in sources.values())>4*LIMIT:
                raise ValueError('Review symbol cache size')
            put(cache/name,lib)
            sources[name]=dict(path=name,size=len(lib),sha256=hashlib.sha256(lib).hexdigest(),evidence='pinned raw cache')
        if not lib.startswith(b'EESchema-LIBRARY Version '):raise ValueError('Legacy cache unavailable')
    else:
        json.loads(fetch(pro))
        paths=referenced_sheets(cache/sheet,supply=lambda f:fetch(f.relative_to(cache).as_posix()))
        extra=[p.relative_to(cache).as_posix() for p in paths]
        for n in rows:
            p=P(n)
            if p.parent==root and (p.name in ('fp-lib-table','sym-lib-table') or p.suffix in ('.kicad_sym','.kicad_dru')):
                dependencies.append(n)
            elif p.parent.parent==root and p.parent.suffix=='.pretty' and p.suffix=='.kicad_mod' and p.stem.encode() in raw:
                dependencies.append(n)
        tables={}
        for n in dependencies:
            data=fetch(n)
            if recovery=='embedded' and P(n).name in ('fp-lib-table','sym-lib-table'):
                tables[n]=data
                continue
            if n.endswith('lib-table') and (re.search(rb'(?i)(?:https?|file|git)://|\\\\|[a-z]:[/\\]',data)):
                raise ValueError("Review non-local library table "+n)
            if n.endswith('lib-table') and b'../' in data:
                from boards.ingestion.local_libraries.working import resolve
                spec=resolve(rows,root,P(n).name,data)
                for path in spec['paths']:fetch(path)
                local_libraries[P(n).name]=spec
        if tables:
            from .embedded import inspect
            embedded=inspect(raw,[sch,*[(cache/p).read_bytes() for p in extra]],tables)
    title=v['project']
    if title.lower() in ('pcb','main','board','hardware','working','project','design','default'):
        title=repo.split('/')[-1]
    return dict(repository=repo,revision_sha=rev,project=title,legacy_sheet=legacy,pcb_path=str(pcb),schematic_path=str(sheet),
        project_path=None if eagle else str(pro),**({'historical_cache':historical} if historical else {}),**({'embedded':embedded} if embedded else {}),notices=notices,extra_sheets=extra,dependencies=dependencies,local_libraries=local_libraries,
        pcb_sha256=sources[str(pcb)]['sha256'],schematic_sha256=sources[str(sheet)]['sha256'],source_files=list(sources.values()))


def prepare(v,*,recovery=None):
    dest=RECEIPTS/(v['key']+'.json')
    if dest.is_file():
        saved=json.loads(dest.read_bytes())
        if saved.get('proposed_id'):
            # Receipts with a staged board may include a manual scope veto.
            # Re-evaluation belongs to the explicit review path only.
            return saved
    if v.get('proposed_id'):
        packet=json.loads((ROOT/v['packet']).read_bytes())
        _,identifier=stage(packet,base=ROOT,live=LIVE)
        if identifier!=v['proposed_id']:
            raise ValueError('Proposed ID changed')
    else:
        with TemporaryDirectory(prefix='oomp-input-') as tmp:
            packet=acquire(v,Path(tmp),recovery=recovery)
            if recovery=='distinct_folder':
                packet['distinct_folder']=P(packet['pcb_path']).parent.parent.name
            _,identifier=stage(packet,Path(tmp),ROOT,live=LIVE)
            put(D/'packets'/(v['key']+'.json'),packet)
    saved=dict(v,proposed_id=identifier,notices=packet['notices'],decision='awaiting licence and identity review')
    put(dest,saved)
    return saved


def run(batch):
    plan=ROOT/'plan.json'
    from boards.definitions.sources.working import checksum
    if checksum(plan)!=json.loads((D/'snapshot.json').read_bytes())['sha256']:
        raise ValueError("Changed inventory")
    with queue_lock(D/'acquisition'):
        from .inventory import leads
        for v in leads():
            if v['batch']!=batch:continue
            if (RECEIPTS/(v['key']+'.json')).exists():continue
            try:
                r=prepare(v)
                print(v['rank'],r['proposed_id'],flush=True)
            except Exception as exc:
                print(v['rank'],type(exc).__name__,str(exc)[:220],flush=True)
                put(RECEIPTS/(v['key']+'.json'),dict(v,decision='hold',error=str(exc)))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--batch',type=int,required=True)
    run(parser.parse_args().batch)

