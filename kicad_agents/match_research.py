"""Group matching evidence from visited workbooks for the next agent review."""
from collections import defaultdict

from .work_queue import load_json, save_json
from .project_stages import evidence_path


def update_research(path, boards):
    old = load_json(path, {})
    selected = {board.name for board in boards}
    keys = ('value', 'footprint', 'library_id', 'manufacturer', 'mpn')
    groups = defaultdict(list)
    covered = set(old.get('covered_projects', [])) - selected
    for group in old.get('groups', []):
        key = tuple(group['fields'][k] for k in keys)
        groups[key].extend(item for item in group['references'] if item['project'] not in selected)
    for board in boards:
        unmatched = load_json(evidence_path(board, 'data/generated_data/unmatched_parts.json'))
        if unmatched is None:
            continue
        covered.add(board.name)
        for item in unmatched['components']:
            fields = item['fields']
            key = tuple(str(fields.get(k) or '').strip() for k in keys)
            match = item['match']
            groups[key].append({'project': board.name, 'reference': item['reference'],
                                'status': match['status'], 'reasons': match.get('reasons', [])})
    rows = [{'fields': dict(zip(keys, key)), 'references': sorted(refs, key=lambda r: (r['project'], r['reference']))}
            for key, refs in sorted(groups.items()) if refs]
    rows.sort(key=lambda group: -len(group['references']))
    save_json(path, {'covered_projects': sorted(covered), 'groups': rows})
