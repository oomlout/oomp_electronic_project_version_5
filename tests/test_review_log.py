import json
from functools import partial

from kicad_agents.review_log import JOURNAL, export_review, log_job
from kicad_agents.work_queue import run_queue, save_json
from kicad_agents.workbook_stages import Stage


def test_review_evidence_ranking_retry_and_backfill(tmp_path, capsys):
    boards = [tmp_path/'parts'/name for name in ('one', 'two')]
    cache, report = tmp_path/'cache', tmp_path/'report'
    candidates = [{'oomp_id': 'chip_a', 'score': 0.8, 'reasons': ['package']}]
    def component(ref, status):
        return {'reference': ref, 'pcb': {'value': 'ADC123', 'library_id': 'Package:TSSOP',
                'pads': [{'number': i, 'net': net} for i, net in enumerate(('A', 'B', 'C'), start=1)]},
                'oomp': {'status': status, 'proposed_oomp_id': 'chip_a', 'candidates': candidates,
                         'reasons': ['Eagle-import artwork' if status == 'not_applicable' else 'review']}}
    outputs = ('data/generated_data/project.json', 'data/blender/coverage.json')
    for board in boards:
        save_json(board/outputs[0], {'components': [component('U1', 'ambiguous'),
                  component('U2', 'blocked'), component('U$3', 'not_applicable'), component('C1', 'matched')]})
        save_json(board/outputs[1], {'placements': [{'reference': 'J1', 'status': 'missing_model',
                  'oomp_id': 'header', 'reason': 'STEP missing'}, {'reference': 'U1', 'status': 'unmatched'}]})
    graph = {stage: Stage(deps, lambda *_: {}, lambda board, f=f: [board/f], lambda board: None)
             for stage, deps, f in zip(('match', 'assembly'), ((), ('match',)), outputs)}
    log = partial(log_job, report)
    run_queue(boards, graph, cache, seed=5, on_result=log)
    lines = capsys.readouterr().out.splitlines()
    assert any(line.startswith('        [') and '1/3 matched (33.3%), 1 excluded' in line for line in lines)
    for ref, status in [('U1', 'ambiguous'), ('U2', 'blocked')]:
        assert any(line.startswith('            [') and f'{ref} | ADC123' in line
                   and f'{status} | review' in line for line in lines)
    first = export_review(report, cache, tmp_path/'parts')
    assert first['completed_boards_by_stage'] == {'match': 2, 'assembly': 2}
    assert len(first['quick_wins']) == 3
    assert all(g['affected_references'] == g['boards'] == 2 for g in first['quick_wins'])
    ambiguous = next(g for g in first['quick_wins'] if g['kind'] == 'ambiguous')
    assert ambiguous['references'][0]['candidates'] == candidates
    assert ambiguous['evidence_hints'] == ['proposed ID appears among catalogue candidates']
    assert first['blocked_by_review'][0]['affected_references'] == 2
    assert len((report/JOURNAL).read_text().splitlines()) == 4
    run_queue(boards, graph, cache, seed=5, on_result=log)
    reused = [json.loads(line) for line in (report/JOURNAL).read_bytes().splitlines()][4:]
    assert len(reused) == 2 and all(e['status'] == 'current' for e in reused)
    assert all(e['match_summary']['percent'] == 33.3 and e['logged_at_utc'] for e in reused)

    # An interrupted journal write must not consume the next event.
    with (report/JOURNAL).open('ab') as stream:
        stream.write(b'{"project":')
    save_json(boards[0]/outputs[0], {'components': []})
    run_queue(boards[:1], graph, cache, seed=5, force=['match'], on_result=log)
    events = [json.loads(line) for line in (report/JOURNAL).read_bytes().splitlines()]
    assert len(events) == 7 and events[-1]['issues'] == []
    assert events[-1]['match_summary']['percent'] is None
    latest = export_review(report, cache, tmp_path/'parts')
    assert latest['quick_wins'][0]['kind'] == 'missing_model'
    assert latest['quick_wins'][0]['affected_references'] == 2
    assert latest['blocked_by_review'][0]['affected_references'] == 1
    # Legacy workers only have per-board evidence and queue checkpoints.
    (report/JOURNAL).unlink()
    assert export_review(report, cache, tmp_path/'parts')['quick_wins'] == latest['quick_wins']

    def broken(_):
        raise RuntimeError('KiCad cannot export')
    graph['assembly'].execute = broken
    run_queue(boards[:1], graph, cache, seed=7, force=['assembly'], on_result=log)
    assert json.loads((report/JOURNAL).read_bytes().splitlines()[-1])['error'] == 'KiCad cannot export'
    failed = export_review(report, cache, tmp_path/'parts')
    assert failed['stage_failures'] == [{'project': 'one', 'stage': 'assembly', 'error': 'KiCad cannot export'}]
    graph['assembly'].execute = lambda board: None
    run_queue(boards[:1], graph, cache, seed=7, on_result=log)
    assert not export_review(report, cache, tmp_path/'parts')['stage_failures']
