"""Migrate a verified saved match without running CAD, matching, publishing or Git."""
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from contextlib import ExitStack
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import stat
import time
import traceback
import yaml

from project_config import ROOT
from boards.ingestion.collect.catalogue import require, load
from boards.functional_blocks.catalogue.ledger.working import put
from boards.ingestion.processing.cleanup.working import digest
from boards.matching.component_records.working import (
    _identity, _split, _filename, _digest, read_component, Source, Dumper, FORMAT)
from kicad_agents.work_queue import queue_lock
from .uncompress import scratch, AREA

GEN = Path('workbook/data/generated_data')
OLD = 'components.before-yaml'
NEW = 'components.to-yaml'
MARK = 'rollout-pending.json'
WHITELIST = {'component.json','component.yaml','schematic/working.yaml','schematic/size.yaml',
             'pcb/working.yaml','pcb/size.yaml','oomp/working.yaml','oomp/match.yaml'}
SAFE_RUN = re.compile('run-[a-z0-9_]{8}')
GENERATOR = 'kicad_agents.kicad_processing_agent'
IO = ThreadPoolExecutor(4)


def direct(path):
    require(path.resolve(strict=True) == path.absolute() and not path.is_symlink(), 'Indirect path '+str(path))
    return path


def emit(data):
    return yaml.dump(data, Dumper=Dumper, allow_unicode=True, sort_keys=False, width=120).encode()


def assemble(raw, original, instance, local, header):
    """Reuse emitted YAML for large per-instance connection lists, preserving their bytes."""
    raw = raw.replace(b'\r\n',b'\n')
    first, _, rest = raw.partition(b'\n')
    require(first.startswith(b'reference:') and rest.startswith((b'schematic:', b'name:')), 'Unrecognised component YAML')
    rest, sep, tail = rest.rpartition(b'\ngenerated_directory: ')
    require(sep and tail.strip().decode() == original['generated_directory'], 'Unexpected legacy reference')
    if local:
        # Relocate exactly the shared keys of pcb.size. Keep placed bounds on the instance.
        a = rest.index(b'\npcb:\n')
        a = rest.index(b'\n  size:\n', a) + len(b'\n  size:\n')
        b = re.compile(rb'^(?:  [^ ]|[^ ])', re.M).search(rest,a)
        end = b.start() if b else len(rest)
        fields = re.split(rb'(?=^    [a-zA-Z_0-9]+:)',rest[a:end],flags=re.M)
        keep = []
        seen = set()
        for field in fields:
            name = field.partition(b':')[0].strip().decode()
            if name in local:
                seen.add(name)
            else:
                keep.append(field)
        require(seen == set(local), 'Incomplete local geometry')
        rest = rest[:a]+b''.join(keep)+rest[end:]
    return first+b'\n'+header+rest+b'\ngenerated_file: '+instance['generated_file'].encode()+b'\n'


def read_source(g,original):
    rel = original['generated_directory']
    require(re.fullmatch(r'components/[a-zA-Z_0-9-][a-zA-Z_.0-9-]*',rel), 'Unsafe reference')
    src = direct(g/rel)
    snapshot = src/'oomp/working.yaml'
    content = direct(snapshot).read_bytes() if snapshot.is_file() else None
    old_json = direct(src/'component.json').read_bytes()
    require(json.loads(old_json)==original, 'Changed legacy component '+rel)
    return original, content, direct(src/'component.yaml').read_bytes()


def convert(g, target, row, project, manifest):
    if row['files']:
        direct(g/'components')
    items = project['components'] + project.get('mounting_hole_items',[])
    entries = [v for v in items if v.get('generated_directory')]
    require(manifest['generated_by'] == GENERATOR and
            sorted(x['generated_directory'] for x in entries) ==
            sorted('components/'+s for s in manifest['component_directories']), 'Manifest mismatch')
    require(len(entries) == row['files'], 'Inventory changed')
    used, files, bases, paths = set(), {}, {}, {}
    inherited = 0
    order = lambda item: [int(k) if k.isdigit() else k.casefold() for k in re.split(r'([0-9]+)',item['reference'])]
    for original,content,raw in IO.map(lambda x:read_source(g,x),sorted(entries,key=order)):
        rel = original['generated_directory']
        name = _filename(original['reference'], used)
        paths[rel] = name
        rec = dict(original)
        del rec['generated_directory']
        rec['generated_file'] = 'components/'+name
        instance, local = _split(rec)
        snapshot_sha = _digest(content) if content is not None else None
        identity = _identity(rec)
        key = (identity, json.dumps(local,sort_keys=True), snapshot_sha) if identity and (local or content) else None
        duplicate = key is not None and key in bases
        if duplicate:
            base = bases[key]
            header = f'inherits: {base}\nparent_sha256: {files[base]}\n'.encode()
            inherited += 1
        else:
            definition = dict(local_measurements=local)
            if content is not None:
                definition['oomp_working_yaml'] = Source(content.decode('utf8'))
            header = emit({'definition':definition})
            if key is not None:
                bases[key] = name
        try:
            data = assemble(raw,original,instance,local,header)
        except (ValueError, UnicodeError):
            data = emit({'reference':rec['reference']})+header+emit({k:v for k,v in instance.items() if k!='reference'})
        path = target/name
        if path.exists():
            require(path.read_bytes()==data, 'Unexpected file in migration stage')
        else:
            with path.open('xb') as fp:
                fp.write(data)
        files[name] = _digest(data)
        restored = read_component(path)
        if content is not None:
            require(restored.pop('oomp_working_yaml').encode()==content, 'Library mismatch')
        require(restored==rec,'Readback differs '+name)
    return dict(generated_by=GENERATOR,format=FORMAT,component_files=files,
                legacy_paths=paths,analysis_sha256=row['sha'],inherited=inherited)


def purge(folder, names, cutoff):
    # Only retire the generator's known files. Keep unknown files and newer edits in place.
    if not folder.exists():
        return 0
    direct(folder)
    require(folder.name==OLD and folder.parent.name=='generated_data','Invalid legacy root')
    def retire(name):
        removed = 0
        require(re.fullmatch(r'[a-zA-Z_0-9-][a-zA-Z_.0-9-]*',name), 'Unsafe component folder')
        p=folder/name
        if not p.is_dir():
            return 0
        direct(p)
        for sub in ('pcb','oomp','schematic',''):
            base=p/sub
            if not base.is_dir():
                continue
            direct(base)
            with os.scandir(base) as entries:
                for entry in entries:
                    if (sub+'/' if sub else '')+entry.name not in WHITELIST:
                        continue
                    info=entry.stat(follow_symlinks=False)
                    if (stat.S_ISREG(info.st_mode) and not getattr(info,'st_file_attributes',0) & 1024 and
                            info.st_mtime_ns <= cutoff and info.st_ctime_ns <= cutoff):
                        os.unlink(entry.path)
                        removed+=info.st_size
            try:
                base.rmdir()
            except OSError:
                pass
        return removed
    removed = sum(IO.map(retire,names))
    try:
        folder.rmdir()
    except OSError:
        pass
    return removed


def migrate(row):
    started=time.monotonic()
    name=row['id']
    dest=AREA/'receipts'/(name+'.json')
    try:
        if dest.exists():
            return dict(status='already')
        require(SAFE_RUN.fullmatch(row['verified']), 'Invalid run')
        source=scratch(row)
        board=ROOT/'parts'/name
        live=direct(board/'data_not_in_git')
        original=direct(source/row['verified']/GEN)
        g=live/row['verified']/GEN
        require(g.resolve()==g, 'Redirected live project')
        with ExitStack() as locks:
            for path in sorted({source,live}):
                locks.enter_context(queue_lock(path))
            cfg=ROOT/'config/part_details'/name
            # Read the live definition and source manifest before touching even the scratch copy.
            for p in (cfg/'working.yaml', cfg/'original/source_manifest.yaml'):
                require(direct(p).read_bytes().strip(),'Missing definition or manifest')
            report=board/'oomp_normalized/oomp/matches.json'
            matched=load(report)
            require(matched['analysis_sha256']==row['sha'],'Published analysis changed')
            project_path=direct(original/'project.json')
            require(digest(project_path)==row['sha'],'Saved analysis changed')
            cutoff=project_path.stat().st_mtime_ns
            if original!=g:
                g.mkdir(parents=True,exist_ok=True)
                if not (g/'project.json').exists():
                    put(g/'project.json',project_path.read_bytes())
                require(digest(g/'project.json')==row['sha'],'Intake copy changed')
            pending=g/MARK
            old=g/OLD
            new=g/NEW
            folder=g/'components'
            manifest=g/'generated_manifest.json'
            if not pending.is_file():
                require(not old.exists() and (original==g or not folder.exists()),'Unexpected prior files')
                current=load(original/'generated_manifest.json')
                project=load(project_path)
                require({x['reference']:x['oomp'] for x in project['components']}==matched['references'],'Match disagreement')
                new.mkdir(exist_ok=True)
                direct(new)
                info=convert(original,new,row,project,current)
                del project
                require(set(info['component_files'])==set(os.listdir(new)),'Stage file mismatch')
                put(pending,info)
            info=load(pending)
            require(info['analysis_sha256']==row['sha'],'Interrupted run changed')
            if new.exists():
                direct(new)
                if folder.exists():
                    require(original==g and not old.exists(), 'Ambiguous backup')
                    direct(folder).rename(old)
                new.rename(folder)
            direct(folder)
            def verify(pair):
                filename, sha = pair
                require(Path(filename).name==filename and digest(folder/filename)==sha,'Output integrity '+filename)
            list(IO.map(verify, info['component_files'].items()))
            put(manifest,info)
            require(load(manifest)==info,'Manifest drift')
            removed=purge(old,[s.split('/')[-1] for s in info['legacy_paths']],cutoff)
            result=dict(status='ok',id=name,run=row['verified'],analysis=row['sha'],matches=digest(report),
                        manifest=digest(manifest),count=len(info['component_files']),inherited=info['inherited'],
                        removed=removed,retained=old.exists(),seconds=round(time.monotonic()-started,2))
            put(dest,result)
            pending.unlink(missing_ok=True)
            return result
    except Exception as exc:
        return dict(id=name,status='error',error=str(exc),trace=traceback.format_exc())


def status(message):
    print(time.strftime('[%H:%M:%S]'),message,flush=True)


def saved(row):
    path=AREA/'receipts'/(row['id']+'.json')
    if not path.is_file():
        return False
    receipt=load(path)
    require(receipt.get('status')=='ok' and receipt['id']==row['id'] and
            receipt['run']==row['verified'] and receipt['analysis']==row['sha'] and
            receipt['count']==row['files'], 'Damaged receipt: '+str(path))
    return True


def run(args, plan):
    completed=[r for r in plan if saved(r)]
    done={r['id'] for r in completed}
    eligible=[r for r in plan if r['id'] not in done and (not args.only or args.only in r['id'])]
    eligible.sort(key=lambda x:x['bytes'],reverse=True)
    rows=eligible[:args.limit]
    total=len(plan)
    status(f'{len(done):,}/{total:,} verified | {total-len(done):,} left | '
           f'{len(rows):,} selected | {shutil.disk_usage(ROOT).free/2**30:.2f} GiB free')
    if args.dry_run:
        status('Preview only. No files changed.')
        for row in rows[:3]:
            status(f'    {row["id"]} | {row["files"]:,} records')
        return 0
    stop=AREA/'stop'
    stop.unlink(missing_ok=True)
    if not rows:
        status('No pending projects in this selection.')
        return 0
    errors=passed=0
    started=time.monotonic()
    status(f'{args.workers} workers | events in {AREA / "events.jsonl"}')
    with (AREA/'events.jsonl').open('a',encoding='utf8',buffering=1) as fp:
        with ProcessPoolExecutor(args.workers) as pool:
            for start in range(0,len(rows),args.workers):
                if stop.exists() or shutil.disk_usage(ROOT).free<5*2**30:
                    status('Paused. '+('Stop requested.' if stop.exists() else 'Less than 5 GiB free.'))
                    return 130
                batch=rows[start:start+args.workers]
                for row in batch:
                    status(f'    Migrating {row["id"]} | {row["files"]:,} components')
                for i,result in enumerate(pool.map(migrate,batch),start+1):
                    print(json.dumps(result),file=fp)
                    if result['status']=='error':
                        errors+=1
                        status(f'    Deferred {result["id"]} | {result["error"]}')
                    else:
                        passed+=1
                        status(f'    Verified {result["id"]} | {result["count"]} YAML | '
                               f'{result["inherited"]} inherited | {result["seconds"]}s')
                        if result['retained']:
                            status('    Preserved additional or edited files in '+OLD)
                    elapsed=time.monotonic()-started
                    progress=len(done)+passed
                    status(f'{progress:,}/{total:,} ({progress/total:.1%}) | {total-progress:,} left | '
                           f'{errors} deferred | {3600*i/max(elapsed,0.1):.1f} boards/h | '
                           f'{shutil.disk_usage(ROOT).free/2**30:.2f} GiB free')
    status(f'{passed:,} migrated this run, {errors:,} deferred. Rerun to retry pending boards.')
    return int(errors>0)


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--limit',type=int,help='Process at most N pending projects')
    p.add_argument('--workers',type=int,default=2,choices=range(1,5))
    p.add_argument('--only',help='Filter project IDs by substring')
    mode=p.add_mutually_exclusive_group()
    mode.add_argument('--stop',action='store_true')
    mode.add_argument('--dry-run',action='store_true')
    args=p.parse_args(argv)
    if args.limit is not None and args.limit<1:
        p.error('--limit must be positive')
    if args.stop:
        put(AREA/'stop','stop requested')
        status('Stop requested. Current projects will finish first.')
        return 0
    if not (AREA/'plan.json').is_file():
        if args.dry_run:
            status('No local rollout inventory yet. Run without --dry-run to discover saved matches.')
            return 0
        status('Locating saved matches and checking analysis hashes.')
        from .inventory import main as discover
        discover()
    plan=load(AREA/'plan.json')
    require(len({r['id'] for r in plan})==len(plan) and all(
        re.fullmatch('oomp_project_github_[a-z0-9_]+',r['id']) and SAFE_RUN.fullmatch(r['verified'])
        for r in plan), 'Invalid rollout plan')
    if args.dry_run:
        return run(args,plan)
    with queue_lock(AREA/'migrate'), queue_lock(ROOT/'data_not_in_git/processing'), queue_lock(ROOT/'data_not_in_git/make_all'):
        return run(args,plan)


if __name__=='__main__':
    raise SystemExit(main())
