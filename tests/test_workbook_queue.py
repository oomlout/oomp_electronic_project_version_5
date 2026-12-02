from pathlib import Path

from kicad_agents.work_queue import print_checkpoint_status, run_queue
from kicad_agents.workbook_stages import Stage
from kicad_agents.match_research import update_research
from kicad_agents.work_queue import load_json, save_json
from kicad_agents.workbook_readme import COVERAGE, SETTINGS, workbook_snapshot


def test_readme_score_tracks_physical_placements(tmp_path):
    (tmp_path/SETTINGS).parent.mkdir()
    (tmp_path/SETTINGS).write_text('title: Test board\ndescription: Test description\n')
    assert workbook_snapshot(tmp_path, [])['score'] is None
    rows = [{'reference': 'H1', 'status': 'excluded', 'oomp_id': 'hole'}]
    save_json(tmp_path/COVERAGE, {'placements': rows})
    assert workbook_snapshot(tmp_path, [])['score'] is None
    rows += [{'reference': ref, 'status': 'missing_model', 'oomp_id': 'chip'} for ref in ('U1', 'U2')]
    rows += [{'reference': 'R1', 'status': 'placed', 'oomp_id': 'resistor'},
             {'reference': 'SW1', 'status': 'unmatched', 'oomp_id': None}]
    save_json(tmp_path/COVERAGE, {'placements': rows})
    snapshot = workbook_snapshot(tmp_path, [])
    assert (snapshot['matched'], snapshot['placed'], snapshot['total'], snapshot['score']) == (3, 1, 4, 50)
    assert snapshot['gaps'][0]['refs'] == ['U1', 'U2']


def test_budget_resume_failure_and_replay(tmp_path):
    boards = [tmp_path/'one', tmp_path/'two']
    for board in boards:
        board.mkdir()
    calls = []
    fail = set()
    def stage(name, dependencies):
        def execute(board):
            calls.append((board.name, name))
            if name in fail:
                raise RuntimeError('interrupted')
            (board/name).write_text(name)
        return Stage(dependencies, lambda board, files: {'input': files.get(board/'input')},
                     lambda board: [board/name], execute)
    graph = {'extract': stage('extract', ()), 'match': stage('match', ('extract',)),
             'render': stage('render', ('match',))}
    cache = tmp_path/'state'
    counter = iter([0, 0, 60])
    first = run_queue(boards, graph, cache, seed=2, minutes=0.5, clock=lambda: next(counter))
    assert len(calls) == 1 and first['pending'] == 5
    second = run_queue(boards, graph, cache, seed=2)
    assert len(calls) == 6 and not second['failures']
    replay = run_queue(boards, graph, cache, seed=99, replay=second['jobs'])
    assert [(j['project'], j['stage']) for j in replay['jobs']] == [(j['project'], j['stage']) for j in second['jobs']]
    assert all(j['status'] == 'current' for j in replay['jobs'])
    (boards[0]/'input').write_text('changed')
    fail.add('match')
    broken = run_queue(boards, graph, cache, seed=3)
    assert broken['blocked'] == [{'project': 'one', 'stage': 'render'}]
    fail.clear()
    fixed = run_queue(boards, graph, cache, seed=4)
    assert [j['stage'] for j in fixed['jobs'] if j['status']=='ran'] == ['match', 'render']


def test_cross_board_research_drops_resolved_references(tmp_path):
    boards = [tmp_path/'one', tmp_path/'two']
    file = Path('data/generated_data/unmatched_parts.json')
    for board in boards:
        save_json(board/file, {'components':[{'reference':'U1','fields':{'value':'chip'},
                  'match':{'status':'unmatched','reasons':['conflicting evidence']}}]})
    report = tmp_path/'research.json'
    update_research(report, boards)
    assert len(load_json(report)['groups'][0]['references']) == 2
    save_json(boards[0]/file, {'components':[]})
    update_research(report, boards[:1])
    assert [r['project'] for r in load_json(report)['groups'][0]['references']] == ['two']


def test_render_progress_distinguishes_saved_reused_and_incomplete(tmp_path, capsys):
    board = tmp_path/'example'
    board.mkdir()
    cache = tmp_path/'cache'
    output = board/'studio.png'
    stages = {'blender': Stage((), lambda *_: {}, lambda _: [output],
                               lambda _: output.write_bytes(b'render'))}
    run_queue([board], stages, cache, seed=1)
    console = capsys.readouterr().out
    assert '[1/1] example | blender | running' in console
    assert 'completed in' in console and f'Saved {output}' in console
    run_queue([board], stages, cache, seed=1)
    assert 'already current, reused' in capsys.readouterr().out

    # A failed retry can retain a previous completion time after its inputs are cleared.
    path = cache/'example/jobs.json'
    record = load_json(path)
    record['images'] = {'completed_at': 1}
    save_json(path, record)
    before = path.read_bytes()
    print_checkpoint_status(cache)
    console = capsys.readouterr().out
    assert 'blender      1 complete' in console and 'images       0 complete' in console
    assert 'Latest studio render checkpoint:' in console and path.read_bytes() == before
