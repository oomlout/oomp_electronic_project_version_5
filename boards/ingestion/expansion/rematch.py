"""Refresh an explicitly requested, unchanged local board after a matcher revision."""
import argparse
from .inventory import all_rows
from .cycle import (D,ROOT,INDEX,clock,status,event,write_log,signature,queue_lock,put,json,read,checksum,receipt,
                    local,os,shutil)

def refresh(v):
    from action_run_normalized_eagle import match_is_current,FileHashes
    key=v['key']
    with queue_lock(D):
        old=status(v)
        interrupted=(old['status']=='error' and old.get('stage')=='cad'
                     and old.get('error','').startswith('Review obsolete linked output: '))
        if not interrupted and old['status'] not in ('partial','verified locally') or old.get('integrated'):
            raise ValueError('Review registered state')
        path=ROOT/'config/part_details'/v['proposed_id']
        cfg=read(path/'working.yaml')
        manifest=read(path/'original/source_manifest.yaml')
        if (cfg['catalogue_expansion']['key']!=key or manifest['upstream_commit']!=v['revision_sha']):
            raise ValueError('Source mismatch')
        proof=D/'proof'/(key+'.json')
        board=ROOT/'parts'/path.name
        if interrupted:
            archived,=list((D/'amendments'/key).glob('*/retired.json'))
            backup=archived.parent
            if proof.exists() or backup.name!=checksum(archived):raise ValueError('Review previous proof')
            prior=json.loads(archived.read_bytes())
            old=json.loads((backup/'prior.json').read_bytes())
            state=json.loads((board/'data_not_in_git/published_sha256.json').read_bytes())
            records=signature(v)
            expected=prior['files'].copy()
            for item in ('oomp/matches.json','presentation/unmatched_parts.json','presentation/part_counts.json'):
                section,name=item.split('/')
                expected[(board/'oomp_normalized'/item).relative_to(ROOT).as_posix()]=state[section][name]
            # Publication updates generated YAML below the authored marker.
            # Compare the authored prefix to the recorded recovery snapshot.
            yaml=(path/'working.yaml').relative_to(ROOT).as_posix()
            import hashlib
            marker=b'# BEGIN generated'
            saved=backup/yaml
            expected_prefix=(hashlib.sha256(saved.read_bytes().split(marker)[0]).hexdigest() if saved.exists()
                else (D/'recovery'/(key+'-authored.sha256')).read_text().strip())
            active=(ROOT/yaml).read_bytes()
            if marker not in active or hashlib.sha256(active.split(marker)[0]).hexdigest()!=expected_prefix:
                raise ValueError('Authored YAML changed')
            expected[yaml]=records[yaml]
            if expected!=records or not match_is_current(board,FileHashes()):
                raise ValueError('Unexpected drift during rematch')
        else:
            prior=json.loads(proof.read_bytes())
            if signature(v)!=prior['files']:raise ValueError('External edit or interrupted refresh')
        if not interrupted and match_is_current(board,FileHashes()):
            print(key,'current',flush=True)
            return
        if not interrupted:backup=D/'amendments'/key/checksum(proof)
        for p in [] if interrupted else [proof,path/'working.yaml',path/'functional_blocks.yaml',INDEX.parent/'checks'/proof.name,
                  board/'oomp_normalized/oomp/matches.json',board/'oomp_normalized/oomp/validation.json',
                  board/'README.md',board/'README_AI.md']:
            dest=backup/p.relative_to(ROOT)
            if dest.exists() and checksum(p)!=checksum(dest):raise ValueError('Backup conflict')
            put(dest,p.read_bytes())
        put(backup/'prior.json',old)
        protected={p:h for p,h in prior['files'].items() if p.startswith('config/') and not p.endswith('/working.yaml')
                   or '/original/' in p or '/original_converted/' in p}
        write_log('batch_events.jsonl',dict(key=key,stage='rematch recovery' if interrupted else 'rematch',prior=backup.name))
        if not interrupted and (backup/'retired.json').exists():raise ValueError('Check earlier rematch')
        if shutil.disk_usage(ROOT).free<8*2**30:raise RuntimeError('Storage reserve')
        if not interrupted:proof.rename(backup/'retired.json')
        event(v,'refreshing',previous=old['utc'])
        local(v)
        latest=status(v)
        if latest['status'] not in ('partial','verified locally') or not proof.exists():
            raise ValueError('Review interrupted rematch '+str(latest.get('error')))
        change=[p for p,h in protected.items() if checksum(ROOT/p)!=h]
        if (change or latest.get('terminals')!=old.get('terminals') or latest.get('pattern')!=old.get('pattern')
                    or latest.get('blocks')!=old.get('blocks') or not match_is_current(board,FileHashes())):
            event(v,'error',stage='rematch',error='Recheck sources, membership and cache '+str(change[:3]))
            raise ValueError('Unexpected difference after matching')
        write_log('batch_events.jsonl',dict(key=key,stage='rematched',before=old.get('components'),after=latest.get('components')))
        print(key,'confirmed unchanged rerun',flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('ranks',type=int,nargs='+')
    args=parser.parse_args()
    with queue_lock(D/'supervisor'):
        rows=all_rows()
        for i in args.ranks:
            if (D/'stop_after_board').exists():break
            v=receipt(rows[i-1])
            if v['rank']!=i:raise ValueError('Invalid rank')
            os.environ['KICAD_CLI']=os.environ['KICAD_IMPORT_CLI' if v['path'].endswith('.brd') else 'KICAD_STABLE_CLI']
            try:refresh(v)
            except Exception as e:
                write_log('batch_events.jsonl',dict(key=v['key'],stage='rematch review',error=str(e)))
                print(i,str(e),flush=True)

