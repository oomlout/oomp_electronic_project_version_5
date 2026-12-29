"""Install one new definition atomically, with a recoverable intent before rename."""
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
from time import monotonic
import os
import hashlib
import json
import re
import shutil

from .catalogue import (STAGE, SITE, ROOT, CONFIG, D, check_packet, checksum, checked,
                        inspect, load, read, require, short)
from boards.functional_blocks.catalogue.ledger.working import put


def utc():
    return datetime.now(timezone.utc).isoformat()


def event(row):
    with (SITE/'events.jsonl').open('a',encoding='utf8') as log:
        print(json.dumps(dict(row, utc=utc()), ensure_ascii=False),file=log,flush=True)
        os.fsync(log.fileno())


def authored(cfg):
    return (cfg/'working.yaml').read_bytes().split(b'# BEGIN generated CAD (',1)[0]


def verified_copy(src, dest, manifest, body):
    """Only write a new, isolated directory. Leave any existing folder untouched."""
    dest.mkdir(parents=True,exist_ok=False)
    (dest/'working.yaml').write_bytes(body)
    if manifest.get('symbol_recovery'):
        from boards.ingestion.legacy_recovery.production.library import verified
        verified(src,manifest)
        (dest/'recovery').mkdir()
        for file in ('working-cache.kicad_sym','evidence.json'):
            shutil.copyfile(src/'recovery'/file,dest/'recovery'/file)
        verified(dest,manifest)
    (dest/'original').mkdir()
    for name in ['source_manifest.yaml',*[r['path'] for r in manifest['files']]]:
        path = checked(src/'original',name)
        require(path.resolve()==path,'Redirected source')
        target = checked(dest/'original',name)
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(path,target)


def live_proof(row):
    board = row['id']
    require(re.fullmatch('oomp_project_github_[a-z0-9_]+',board), 'Unsafe board ID')
    cfg = ROOT/CONFIG/board
    result = inspect(ROOT, board)
    require(hashlib.sha256(authored(cfg)).hexdigest()==row['authored'] and checksum(cfg/'original/source_manifest.yaml')==row['manifest']
            and result['revision']==row['revision'] and result['files']==row['files'], 'Installed definition drift')
    require(read(cfg/'working.yaml')['catalogue_expansion']['key']==row['key'], 'Expansion key mismatch')


def install(src, row):
    board = row['id']
    target = ROOT/CONFIG/board
    require(target.resolve()==target and not target.exists() and not (ROOT/'parts'/board).exists(), 'Destination occupied')
    require(shutil.disk_usage(ROOT).free > row['bytes']*2 + 4*2**30, 'Storage reserve')
    manifest = read(src/'original/source_manifest.yaml')
    body = authored(src)
    temp = SITE/'transfers'
    temp.mkdir(exist_ok=True)
    require(temp.resolve()==temp and temp.stat().st_dev==target.parent.stat().st_dev, 'Unsafe transfer volume')
    with TemporaryDirectory(dir=temp) as tmp:
        folder = Path(tmp)/board
        verified_copy(src, folder, manifest, body)
        require(checksum(folder/'working.yaml')==row['authored'] and
                checksum(folder/'original/source_manifest.yaml')==row['manifest'], 'Staged metadata changed')
        from boards.ingestion.sources.working import verify
        verify(folder/'original',manifest)
        intent = SITE/'transactions'/(row['key']+'.json')
        if intent.exists():
            old=load(intent)
            require(all(old[k]==row[k] for k in ('key','id','revision','manifest','authored')), 'Conflicting intent')
        else:
            put(intent,row)
        event(dict(row,status='installing'))
        require(not target.exists() and target.resolve()==target and not (ROOT/'parts'/board).exists(), 'Concurrent installation')
        folder.rename(target)
    live_proof(row)


def register(index, board, identities, blob=None):
    keys = [*identities,'id:'+board,'short:'+short(board)]
    if blob:
        keys.append('blob:'+blob)
    for key in keys:
        index.setdefault(key,board)


def precheck(v, index, result):
    """Honor existing identities, including previous intake runs."""
    board = v['proposed_id']
    require(re.fullmatch('oomp_project_github_[a-z0-9_]+',board),'Invalid proposed ID')
    result['id'] = board
    target = ROOT/CONFIG/board
    if target.exists():
        require(target.resolve()==target,'Redirected target')
        actual = read(target/'original/source_manifest.yaml')
        meta = read(target/'working.yaml')
        if meta.get('catalogue_expansion',{}).get('key')==v['key']:
            require(actual['upstream_commit']==v['revision_sha'] and meta['project_git_ref']==v['revision_sha']
                    and meta['project_github_url'].lower().rstrip('/')=='https://github.com/'+v['repository'].lower(),
                    'Installed identity changed')
            intent = SITE/'transactions'/(v['key']+'.json')
            if intent.is_file():
                old = load(intent)
                live_proof(old)
                result.update(old,status='ingested',recovered=True)
                register(index,board,old['identities'],old['pcb_blob'])
            else:
                result.update(status='already_present',manifest=checksum(target/'original/source_manifest.yaml'),
                              authored=hashlib.sha256(authored(target)).hexdigest())
            return True
    return False


def process(v, index, result, root=STAGE, packet_file=None, dry=False):
    if precheck(v,index,result):
        return
    board = result['id']
    cfg = root/CONFIG/board
    if packet_file is None:
        ident = load(D/'identity'/(v['key']+'.json'))
        require(ident['board']==board and ident['key']==v['key'] and not ident.get('reason')
                and not ident.get('conflicts'), 'Earlier identity review unresolved')
        packet_file = checked(STAGE,v['packet']) if v.get('packet') else D/'packets'/(v['key']+'.json')
    packet = load(packet_file)
    info = check_packet(v,root,board,packet)
    result.update(info,authored=hashlib.sha256(authored(cfg)).hexdigest(),packet=checksum(packet_file))
    for k in info['identities']:
        if k in index:
            result.update(status='deferred' if k.startswith('family:') else 'duplicate',reason=k,existing=index[k])
            return
    require('id:'+board not in index and 'short:'+short(board) not in index,'ID or short ID collision')
    result['installed_bytes'] = result['bytes']+len(authored(cfg))+(cfg/'original/source_manifest.yaml').stat().st_size
    if dry:
        result['status']='preview'
        return
    install(cfg,result)
    register(index,board,result['identities'],result['pcb_blob'])
    result['status']='ingested'
