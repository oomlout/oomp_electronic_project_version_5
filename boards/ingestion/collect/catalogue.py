"""Read the frozen plan and independent source receipts. Never change production state."""
import hashlib
import json
from functools import lru_cache
import re
from pathlib import PurePosixPath as P
from urllib.parse import unquote

from project_config import ROOT
from boards.definitions.working import read
from boards.definitions.sources.working import checksum, checked
from boards.ingestion.proposals.working import relative
from boards.ingestion.proposals.shortlist import make_row
from boards.ingestion.source_check.working import inspect

STAGE = ROOT/'data_not_in_git/next_catalogue'
D = STAGE/'expansion'
SITE = STAGE/'intake'
CONFIG = 'config/part_details'
DISCOVERY = 'c01f126b1768712e57b8793b6910da74331a5f566e36fff947d0f18f0b68a76f'


def load(p):
    return json.loads(p.read_bytes())


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def inventory():
    start = load(SITE/'initial.json')
    require(start['plan'] == checksum(STAGE/'plan.json') == load(D/'snapshot.json')['sha256'], 'Changed plan')
    for name, digest in start['paused'].items():
        require(checksum(checked(D,name)) == digest, 'Production checkpoint changed '+name)
    plan = load(STAGE/'plan.json')
    rows = list(plan['queue'])
    for lane in ('alternates','holds'):
        first = rows[-1]['batch']+1
        for i, row in enumerate(plan[lane]):
            rows.append(dict(row, rank=len(rows)+1, batch=first+i//25, lane=lane))
    require(checksum(SITE/'discovery.json') == DISCOVERY, 'Layout discovery snapshot changed')
    pins = {(v['repository'].lower(),v['revision_sha']) for v in rows}
    extra = load(SITE/'discovery.json')
    for v in extra:
        repo, rev = v['repository'],v['revision_sha']
        require((repo.lower(),rev) in pins and v['key']==make_row(repo,v['path'],rev)['key'], 'Unpinned layout')
    rows += extra
    require(len({v['key'] for v in rows})==len(rows), 'Duplicate queue keys')
    for i,v in enumerate(rows,1):
        require(v['rank']==i and re.fullmatch('[0-9a-f]{12}',v['key']), 'Unstable rank or key')
        relative(v['repository'])
    return rows


def receipt(row):
    relative(row['path'])
    file = D/'acquired'/(row['key']+'.json')
    v = load(file) if file.exists() else row
    require(all(v[x]==row[x] for x in ('key','revision_sha','repository','path')), 'Receipt drift')
    return v


@lru_cache(maxsize=32)
def tree(repo, rev):
    t = load(D/'trees'/repo/(rev+'.json'))
    require(t['repo'].lower()==repo.lower() and t['commit']==rev, 'Pinned tree mismatch')
    return t['files']


def short(key):
    return hashlib.md5(key.encode(),usedforsecurity=False).hexdigest()[:6]


def folder_key(design):
    p=P(design)
    if (re.fullmatch(r'board(?:-latest)?|latest',p.name.lower()) and
        re.fullmatch(r'(?:board-)?(?:latest|r\d+)|board',p.parent.name.lower())
        and p.parent.parent.name):
        return str(p.parent.parent).lower()


def adapter_key(repo,design):
    # The pinned Glider screen list uses a separate connector code for each pinout.
    if repo.lower()=='modos-labs/glider' and re.fullmatch(
            'pcb/(?:34p-adapter-[ab]|35p-adapter-a|39p-adapter-[bc]|40p-adapter-ab|50p-adapter-[bc]|mega_adapter|u133_adapter)/adapter',str(design)):
        return P(design).parent.name.replace('-','_')


def family(repo, design):
    adapter=adapter_key(repo,design)
    if adapter:
        return 'family:'+repo.lower()+'/'+adapter
    folder=folder_key(design)
    if folder:
        return 'family:'+repo.lower()+'/folder/'+folder
    name = P(design).name.lower()
    stem = re.sub(r'([ _.-]+(?:(?:v(?:er(?:sion)?)?|r(?:ev(?:ision)?)?)[ _.-]*\d+(?:[._-]\d+)*[a-z]?|rev(?:ision)?[ _.-]*[a-z]\d*|v\d+[a-z]))+$', '', name)
    if stem not in ('pcb','hardware','main','working','board','project','design','default',''):
        return 'family:'+repo.lower()+'/'+stem


def identity(meta):
    repo = meta['upstream_repository'].lower().rstrip('/').removeprefix('https://github.com/').removesuffix('.git')
    path = meta['upstream_design']
    pcb = next(f for f in meta['files'] if f['path'] in ('working.kicad_pcb','working.brd'))
    return [v for v in ('origin:'+repo+'/'+path.lower(),'pcb:'+pcb['sha256'],family(repo,path)) if v]


def check_packet(v, root, board, packet):
    """Bind every preserved byte to its original upstream path, hash and pin."""
    k = v['key']
    info = inspect(root,board)
    cfg = root/CONFIG/board
    m = read(cfg/'original/source_manifest.yaml')
    meta = read(cfg/'working.yaml')
    repo, rev = v['repository'],v['revision_sha']
    stem = P(v['path']).with_suffix('').as_posix()
    require(meta['catalogue_expansion']==dict(key=k,batch=v['batch'],linked_cad=True),'Wrong production settings')
    require(info['revision']==rev and info['repository']=='https://github.com/'+repo.lower()
            and m['upstream_design']==stem, 'Inventory mismatch')
    require(packet['repository'].lower()==repo.lower() and packet['revision_sha']==rev, 'Packet pin mismatch')
    rows = tree(repo,rev)
    if v.get('blob'):
        require(rows[v['path']][0]==v['blob'],'Search and tree blob differ')
    files = {f['path']:f for f in packet.get('source_files',[])}
    eagle = info['format']=='eagle'
    pcb = 'working.brd' if eagle else 'working.kicad_pcb'
    sch = 'working.sch' if eagle or m.get('legacy_sheet') else 'working.kicad_sch'
    names = {}
    for f in m['files']:
        name = f['path']
        relative(name)
        historical = m.get('historical_cache',{}) if name=='working-cache.lib' else {}
        pin = historical.get('commit',rev)
        prefix = 'https://raw.githubusercontent.com/'+repo+'/'+pin+'/'
        url = f['source_url']
        require(url[:len(prefix)].lower()==prefix.lower(), 'Wrong source pin '+name)
        path = unquote(url[len(prefix):])
        relative(path)
        require(path not in names, 'Duplicate source path '+path)
        names[path] = name
        evidence = files.get(path,{})
        if evidence.get('sha256'):
            require(evidence['sha256']==f['sha256'], 'Packet SHA differs '+name)
        if historical:
            require(historical==packet.get('historical_cache') and historical['sha256']==f['sha256']
                    and historical['path']==path, 'Cache provenance mismatch')
        elif path in rows:
            blob,size = rows[path]
            data = (cfg/'original'/name).read_bytes()
            require((size is None or size==len(data)) and
                    hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==blob, 'Wrong Git blob '+path)
        else:
            require(evidence.get('sha256')==f['sha256'], 'Missing pinned file evidence '+path)
    for kind, name in [('pcb',pcb),('schematic',sch)]:
        path = packet[kind+'_path']
        require(names[path]==name and path==stem+P(name).suffix, 'Wrong root '+path)
        require(packet[kind+'_sha256']==next(f['sha256'] for f in m['files'] if f['path']==name), 'Root SHA drift')
    for name in [*packet.get('extra_sheets',[]), *packet.get('dependencies',[]), *packet.get('notices',[])]:
        require(name in names,'Missing dependency or notice '+name)
    if packet.get('project_path'):
        require(packet['project_path'] in names,'Missing project file')
    info.update(identities=identity(m), manifest=checksum(cfg/'original/source_manifest.yaml'),
                pcb_blob=rows[packet['pcb_path']][0],legacy=bool(m.get('legacy_sheet')))
    return info
