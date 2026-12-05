"""Assemble the live score and next milestone for a render-first workbook."""
from collections import defaultdict
import json
from pathlib import Path

import yaml


SETTINGS = Path('data/readme.yaml')
COVERAGE = Path('data/blender/coverage.json')
RENDER = Path('images/pcb_studio.png')
EXPLORER = Path('board_explorer.html')
IBOM = Path('data/interactivehtmlbom/ibom.html')
TEMPLATE = Path('source_file/template_jinja/project_summary/workbook.md.j2')


def workbook_snapshot(board, bom):
    settings = yaml.safe_load((board/SETTINGS).read_text(encoding='utf-8'))
    snapshot = {**settings, 'render': (board/RENDER).is_file(), 'explorer': (board/EXPLORER).is_file(),
                'ibom': (board/IBOM).is_file(), 'coverage': (board/COVERAGE).is_file(), 'score': None,
                'mechanical': (board/'data/generated_data/src/board_mechanical.svg').is_file()}
    if not snapshot['coverage']:
        return snapshot
    rows = json.loads((board/COVERAGE).read_text(encoding='utf-8'))['placements']
    eligible = [r for r in rows if r['status'] != 'excluded']
    matched = sum(bool(r.get('oomp_id')) for r in eligible)
    placed = sum(r['status'] == 'placed' for r in eligible)
    snapshot.update(total=len(eligible), excluded=len(rows)-len(eligible), matched=matched, placed=placed)
    if not eligible:
        return snapshot

    points = matched + placed
    maximum = 2 * len(eligible)
    # Reserve 100 for a complete board, even when rounding a large assembly.
    score = 100 if points == maximum else min(99, round(100 * points / maximum))
    full, remainder = divmod(score, 10)
    bar = '█' * full + ('▌' if remainder >= 5 else '')
    snapshot.update(score=score, bar=bar.ljust(10, '░'))

    # One shared model can complete several placements. Report the largest groups first.
    labels = {ref: row['value'] or row['description'] for row in bom for ref in row['references']}
    groups = defaultdict(list)
    for row in eligible:
        if row['status'] != 'placed':
            key = (row['status'], row.get('oomp_id') or row['reference'], row.get('reason', ''))
            groups[key].append(row['reference'])
    gaps = []
    for (status, _, reason), refs in groups.items():
        refs.sort()
        gaps.append({'status': status, 'label': labels.get(refs[0], ''), 'refs': refs, 'reason': reason})
    gaps.sort(key=lambda g: (-len(g['refs']), g['refs'][0]))
    snapshot['gaps'] = gaps
    return snapshot
