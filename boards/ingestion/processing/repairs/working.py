"""Offline, scoped retry of failed processing checkpoints. No Git, renders or queue edits."""
import argparse
from contextlib import redirect_stdout, redirect_stderr
import json
import re
import shutil

from boards.ingestion.processing.working import OUT, ROOT, SITE, execute, current, require, load, put
from boards.ingestion.collect.transfer import utc
from boards.ingestion.legacy_recovery.production.intake import RUN
from kicad_agents.work_queue import queue_lock

AREA = ROOT/'data_not_in_git/match_repairs'


def freeze():
    path = AREA/'baseline.json'
    require(not path.exists(), 'The failure inventory is already frozen')
    rows = []
    for group, root in [('ordinary',OUT), ('recovery',RUN)]:
        for item in sorted((root/'match').glob('*.json')):
            if not re.fullmatch('[0-9a-f]{12}',item.stem):
                continue
            record = load(item)
            if record.get('status') == 'error':
                require(record['key']==item.stem, 'Unexpected match key')
                rows.append(dict(key=item.stem, id=record['id'], area=group,
                                 finished=record['finished'], reason=record['error']))
    require(rows and len({r['key'] for r in rows})==len({r['id'] for r in rows})==len(rows),
            'Empty or overlapping intake')
    put(path,rows)


def eligible(case):
    from . import syntax, references, special
    from pathlib import Path
    import csv
    reason = case['reason']
    if case['id'] in special.entries() or reason=='Unexpected closing parenthesis':
        return True
    if reason == 'Paper layout':
        return True
    if 'No component or edge geometry' in reason:
        path = AREA/'probe'/(case['key']+'.json')
        probe = load(path) if path.is_file() else {}
        return probe.get('closed') and probe.get('verified') and not probe.get('changed')
    if reason.startswith('Legacy netlist differs'):
        with Path(references.__file__).with_name('reference_sources.tsv').open(encoding='utf8') as src:
            return any(r['board']==case['id'] for r in csv.DictReader(src,delimiter='\t'))
    if reason.startswith(('could not convert string to float','Unsupported legacy record',
                          'Missing or unsupported local alias parent','Ambiguous reference, unit or alternate #')):
        folder = ROOT/'config/part_details'/case['id']/'original'
        cache = folder/'working-cache.lib'
        sheet = folder/'working.sch'
        if cache.is_file() and sheet.is_file() and syntax.applies(sheet.read_bytes()):
            return bool(syntax.normalize(sheet.read_bytes(),cache.read_bytes())[1])
    return False


def verified(row, saved):
    from action_run_normalized_eagle import FileHashes, match_is_current, conversion_inputs, conversion_is_current
    board = ROOT/'parts'/row['id']
    return (saved.get('status') == 'ok' and current(row, saved, None)
            and conversion_is_current(board, conversion_inputs(board))
            and match_is_current(board, FileHashes()))


def run(args):
    roots = {'ordinary': OUT, 'recovery': RUN}
    intake = {'ordinary': load(SITE/'ledger.json'), 'recovery': load(RUN/'intake.json')}
    cases = load(AREA/'baseline.json')
    selected = [r for r in cases if (not args.keys or r['key'] in args.keys)
                and (not args.reason or args.reason in r['reason'])
                and (not args.eligible or eligible(r))]
    require(selected and (not args.keys or set(args.keys) == {r['key'] for r in selected}), 'Check case selection')
    target = AREA/'match'
    target.mkdir(exist_ok=True)
    for i, case in enumerate(selected, 1):
        key, group = case['key'], case['area']
        require(re.fullmatch('[0-9a-f]{12}', key), 'Invalid key')
        row = intake[group][key]
        require(row['id'] == case['id'] and row['status'] == 'ingested', 'Intake mismatch')
        canonical = roots[group]/'match'/(key+'.json')
        old = load(canonical)
        if old.get('status') == 'ok':
            continue
        require(old['id'] == row['id'] and old['finished'] == case['finished']
                and old.get('manifest',row['manifest']) == row['manifest'], 'Failure changed')
        if (AREA/'stop').exists() or shutil.disk_usage(ROOT).free < 6*2**30:
            break
        dest = target/canonical.name
        if dest.exists() and not args.retry:
            continue
        print(utc(), i, '/', len(selected), key, row['id'], flush=True)
        with (AREA/'detail.log').open('a', encoding='utf8') as detail, redirect_stdout(detail), redirect_stderr(detail):
            try:
                result = execute(target, row, None, False)
                if result['status'] == 'ok':
                    require(verified(row, result), 'Unchanged rerun checks failed')
                    backup = AREA/'previous'/canonical.name
                    backup.parent.mkdir(exist_ok=True)
                    if not backup.exists():
                        shutil.copyfile(canonical, backup)
                    require(load(backup) == old == load(canonical), 'Checkpoint changed during retry')
                    put(canonical, result)
            except Exception as exc:
                import traceback
                traceback.print_exc()
                result = dict(status='error', error=str(exc), id=row['id'], key=key, finished=utc())
                put(dest,result)
        with (AREA/'events.jsonl').open('a', encoding='utf8') as stream:
            print(json.dumps(result), file=stream)
        print(utc(), key, result.get('seconds'), result['status'],
              str(result.get('error',result.get('decisions','')))[:180], flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    scope = parser.add_mutually_exclusive_group(required=True)
    scope.add_argument('--reason')
    scope.add_argument('--keys', nargs='+')
    scope.add_argument('--eligible', action='store_true')
    scope.add_argument('--freeze', action='store_true')
    parser.add_argument('--wait', action='store_true')
    parser.add_argument('--retry', action='store_true')
    args = parser.parse_args()
    with queue_lock(AREA,wait=args.wait):
        if args.freeze:
            freeze()
        else:
            run(args)
