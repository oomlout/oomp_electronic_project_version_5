"""Record review evidence when jobs finish and rank outstanding work by impact."""
from collections import Counter, defaultdict
from datetime import datetime, timezone
import json
from pathlib import Path
from tempfile import NamedTemporaryFile

from .oomp_matching_agent import component_fields
from .work_queue import load_json, progress, queue_lock
from .project_stages import evidence_path


EVIDENCE = {'match': 'data/generated_data/project.json', 'assembly': 'data/blender/coverage.json'}
JOURNAL = 'review_events.jsonl'
RANKING = 'quick_wins.json'


def append_entry(path, entry):
    # The caller holds the journal lock. Drop a torn final record
    # left by a killed worker before appending the next complete JSON line.
    line = (json.dumps(entry, ensure_ascii=False, separators=(',', ':')) + '\n').encode('utf-8')
    with path.open('a+b') as stream:
        end = stream.tell()
        if end:
            stream.seek(end - 1)
            if stream.read(1) != b'\n':
                while end:
                    start = max(0, end - 65536)
                    stream.seek(start)
                    newline = stream.read(end - start).rfind(b'\n')
                    if newline >= 0:
                        stream.truncate(start + newline + 1)
                        break
                    end = start
                else:
                    stream.truncate(0)
        stream.write(line)


def match_issues(project):
    for part in project['components']:
        match = part.get('oomp') or {}
        kind = match.get('status')
        evidence = {}
        if kind == 'not_applicable' and part['reference'].startswith('U$'):
            pads = (part.get('pcb') or {}).get('pads', [])
            nets = sorted({p['net'] for p in pads if p.get('number') and p.get('net')
                           and not str(p['net']).lower().startswith('unconnected-')})
            if len(nets) >= 3 and any('artwork' in r.lower() for r in match.get('reasons', [])):
                kind = 'check_artwork_exclusion'
                evidence['named_nets'] = nets
        if kind not in ('unmatched', 'ambiguous', 'blocked', 'check_artwork_exclusion'):
            continue
        fields = component_fields(part)
        ref = fields.pop('reference')
        yield {'kind': kind, 'reference': ref, 'fields': fields,
               'proposed_oomp_id': match.get('proposed_oomp_id'),
               'inferred': match.get('inferred', {}),
               'candidates': match.get('candidates', []), 'reasons': match.get('reasons', []),
               **evidence}


def read_evidence(board, stage):
    data = load_json(evidence_path(board, EVIDENCE[stage]))
    if data is None:
        raise FileNotFoundError(board/EVIDENCE[stage])
    if stage == 'match':
        counts = Counter(part['oomp']['status'] for part in data['components'])
        eligible = sum(counts.values()) - counts['not_applicable']
        matched = counts['matched']
        exclusions = Counter(reason for part in data['components'] if part['oomp']['status'] == 'not_applicable'
                             for reason in part['oomp'].get('reasons', []))
        return {'issues': list(match_issues(data)), 'match_summary': {
            'matched': matched, 'eligible': eligible, 'excluded': counts['not_applicable'],
            'percent': round(100 * matched / eligible, 1) if eligible else None,
            'status_counts': dict(counts), 'exclusion_reasons': dict(exclusions)}}
    return {'issues': [{'kind': row['status'], 'reference': row['reference'], 'oomp_id': row.get('oomp_id'),
             'footprint_uuid': row.get('footprint_uuid'), 'reasons': [row.get('reason', '')]}
            for row in data['placements'] if row['status'] in ('missing_model', 'placement_review')]}


def print_match_report(entry):
    summary = entry['match_summary']
    rate = f"{summary['percent']:.1f}%" if summary['eligible'] else 'no eligible references'
    progress(f"OOMP match: {summary['matched']}/{summary['eligible']} matched ({rate}), "
             f"{summary['excluded']} excluded", indent=8)
    for reason, count in sorted(summary.get('exclusion_reasons', {}).items()):
        progress(f"Excluded {count} | {reason}", indent=12)
    for issue in entry['issues']:
        if issue['kind'] == 'check_artwork_exclusion':
            continue
        fields = issue['fields']
        label = ' | '.join(filter(None, (issue['reference'], fields.get('value'), fields.get('footprint'))))
        reasons = ' '.join(issue['reasons']) or 'No reason recorded'
        progress(f"{label} | {issue['kind']} | {reasons}", indent=12)


def log_job(report_dir, board, event, record):
    stage, status = event['stage'], event['status']
    if status == 'current' and stage != 'match':
        return
    entry = {'project': board.name, 'stage': stage, 'status': status,
             'time': record['failed_at'] if status == 'failed' else record['completed_at']}
    if status == 'failed':
        entry['error'] = event['error']
    elif stage in EVIDENCE:
        entry['source'] = 'parts/' + evidence_path(board, EVIDENCE[stage]).relative_to(board.parent).as_posix()
        try:
            entry.update(read_evidence(board, stage))
            counts = Counter(row['kind'] for row in entry['issues'])
            summary = ', '.join(f'{n} {kind}' for kind, n in counts.items()) or 'no review items'
        except (OSError, ValueError, KeyError) as error:
            entry['review_error'] = str(error)
            summary = f'could not read review evidence: {error}'
        if 'match_summary' in entry:
            print_match_report(entry)
        else:
            progress(summary, indent=8)
    entry['logged_at_utc'] = datetime.now(timezone.utc).isoformat()
    report_dir.mkdir(parents=True, exist_ok=True)
    with queue_lock(report_dir.parent/'build/workbooks/.review-journal', wait=True):
        append_entry(report_dir/JOURNAL, entry)


def journal_entries(journal, offset=0):
    if journal.is_file():
        with journal.open('rb') as stream:
            stream.seek(offset)
            for line in stream:
                if not line.endswith(b'\n'):
                    break
                try:
                    yield stream.tell(), json.loads(line)
                except ValueError:
                    continue


def group_key(row):
    kind = row['kind']
    if 'fields' in row:
        fields = row['fields']
        identity = tuple(fields.get(k) or '' for k in ('value', 'footprint', 'library_id', 'manufacturer', 'mpn'))
        return (kind, *identity) if any(identity) else (kind, row['project'], row['reference'])
    # One missing model can unlock every placement of a catalogue part. Geometry
    # registration failures also need the reason to distinguish different repairs.
    return (kind, row.get('oomp_id') or '', *(row['reasons'] if kind == 'placement_review' else []))


def export_review(report_dir, cache, parts):
    """Read completed checkpoints, including jobs run before live logging existed."""
    groups = defaultdict(list)
    coverage = Counter()
    failures, skipped = [], []
    previous_failures = {(r['project'], r['stage']): r['error']
                         for r in load_json(report_dir/'build_result.json', {}).get('failures', [])}
    # For jobs run with live logging, reuse the compact evidence already recorded.
    # Existing workbooks and an interrupted final journal line fall back to disk.
    logged, backfill = {}, []
    offset = 0
    journal = report_dir/JOURNAL
    for offset, entry in journal_entries(journal):
        if 'issues' in entry:
            logged[entry['project'], entry['stage']] = entry
    for path in sorted(cache.glob('*/jobs.json')):
        board = parts/path.parent.name
        jobs = load_json(path)
        for stage, record in jobs.items():
            failure = record.get('error') or previous_failures.get((board.name, stage))
            if failure and 'inputs' not in record:
                failures.append({'project': board.name, 'stage': stage, 'error': failure})
            if stage not in EVIDENCE or 'inputs' not in record or 'completed_at' not in record:
                continue
            try:
                entry = logged.get((board.name, stage), {})
                if entry.get('time') == record['completed_at']:
                    issues = entry['issues']
                else:
                    evidence = read_evidence(board, stage)
                    issues = evidence['issues']
            except (OSError, ValueError, KeyError) as error:
                skipped.append({'project': board.name, 'stage': stage, 'reason': str(error)})
                continue
            # A running worker clears the checkpoint before replacing its outputs.
            if load_json(path).get(stage) != record:
                skipped.append({'project': board.name, 'stage': stage, 'reason': 'Checkpoint changed during export'})
                continue
            coverage[stage] += 1
            source = 'parts/' + evidence_path(board, EVIDENCE[stage]).relative_to(board.parent).as_posix()
            if entry.get('time') != record['completed_at']:
                backfill.append({'project': board.name, 'stage': stage, 'status': 'ran', 'origin': 'checkpoint',
                                 'time': record['completed_at'], 'source': source, **evidence})
            for row in issues:
                reference = {'project': board.name, 'source': source, **row}
                groups[group_key(reference)].append(reference)

    result = review_result(groups, coverage, failures, skipped)
    report_dir.mkdir(parents=True, exist_ok=True)
    if backfill:
        with queue_lock(report_dir.parent/'build/workbooks/.review-journal', wait=True):
            recorded = {(e['project'], e['stage'], e['time']) for _, e in journal_entries(journal, offset)}
            for entry in backfill:
                if (entry['project'], entry['stage'], entry['time']) not in recorded:
                    append_entry(journal, entry)
    target = report_dir/RANKING
    # A status export and the end of a worker run can publish concurrently.
    with NamedTemporaryFile(dir=report_dir, prefix=RANKING+'.', suffix='.tmp', delete=False) as tmp:
        temp = Path(tmp.name)
    try:
        temp.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
        temp.replace(target)
    finally:
        temp.unlink(missing_ok=True)
    ranked = result['quick_wins']
    progress(f'{len(ranked)} review groups | {sum(g["affected_references"] for g in ranked)} affected references | {target}')
    return result


def review_result(groups, coverage, failures, skipped):
    ranked, blocked = [], []
    for key, refs in groups.items():
        first = refs[0]
        hints = []
        if first.get('oomp_id'):
            hints.append('known OOMP part')
        if first.get('fields', {}).get('mpn'):
            hints.append('manufacturer part number')
        if any(r.get('proposed_oomp_id') == c.get('oomp_id') for r in refs if r.get('proposed_oomp_id')
               for c in r.get('candidates', [])):
            hints.append('proposed ID appears among catalogue candidates')
        group = {'kind': key[0], 'affected_references': len(refs), 'boards': len({r['project'] for r in refs}),
                 'evidence_hints': hints, 'references': refs}
        for field in ('fields', 'oomp_id'):
            if field in first:
                group[field] = first[field]
        (blocked if key[0] == 'blocked' else ranked).append(group)
    for group_list in (ranked, blocked):
        group_list.sort(key=lambda g: (-g['affected_references'], -g['boards'], -len(g['evidence_hints']),
                                       group_key(g['references'][0])))
    return {'as_of_utc': datetime.now(timezone.utc).isoformat(), 'completed_boards_by_stage': dict(coverage),
              'ranking': 'Most affected references first (including schematic-only records), then distinct boards, then available identity evidence. Candidate scores are suggestions.',
              'quick_wins': ranked, 'blocked_by_review': blocked, 'stage_failures': failures, 'skipped': skipped}
