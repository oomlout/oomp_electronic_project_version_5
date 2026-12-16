from functools import partial

import action_run_normalized_eagle as normalized
from kicad_agents.project_stages import ProjectStages, WORK
from kicad_agents.project_usage_action import build_usage_index
from kicad_agents.review_log import log_job
from kicad_agents.work_queue import FileHashes, load_json, run_queue, save_json
from kicad_agents.workbook_stages import WorkbookStages


def board_fixture(root, name):
    board = root / 'parts' / ('oomp_project_' + name)
    base = board / 'oomp_normalized'
    save_json(base / 'original/source_manifest.yaml', {'format': 'kicad', 'upstream_design': name})
    (board / 'working.yaml').write_text('name: example\n')
    converted = base / 'original_converted'
    converted.mkdir()
    (converted / 'working.kicad_pcb').write_text('(kicad_pcb (version 20240108) (generator pcbnew))')
    (converted / 'working.kicad_sch').write_text('(kicad_sch (version 20240108))')
    return board


def test_migrated_generation_preserves_assets_and_reuses_work(tmp_path, monkeypatch):
    board = board_fixture(tmp_path, 'sensor')
    base = board / 'oomp_normalized'
    media = base / 'presentation'
    (media / 'images').mkdir(parents=True)
    (media / 'images/pcb_studio.png').write_bytes(b'previous render')
    (media / 'ibom.html').write_text('previous BOM')
    cache = tmp_path / 'cache'
    original = WorkbookStages.execute

    def execute(self, name, work):
        if name != 'docs':
            return original(self, name, work)
        # Isolate external drawing tools while running the real extract and match.
        for path in self.outputs(name, work):
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('{}')

    monkeypatch.setattr(WorkbookStages, 'execute', execute)

    def generate():
        graph = ProjectStages(cache).make(['docs'])
        return run_queue([board], graph, cache, seed=42, on_result=partial(log_job, tmp_path/'report'))

    first = generate()
    assert not first['failures'] and not first['skipped']
    assert (board / WORK / 'data/kicad_file.kicad_pcb').is_file()
    assert not (board / 'data').exists()
    assert (media / 'board_explorer.html').is_file()
    assert (media / 'images/pcb_studio.png').read_bytes() == b'previous render'
    assert (media / 'ibom.html').read_text() == 'previous BOM'
    assert 'Board explorer' in (board / 'README.md').read_text(encoding='utf-8')
    assert not build_usage_index(board.parent)[1]
    assert 'match_summary' in (tmp_path/'report/review_events.jsonl').read_text(encoding='utf-8')
    assert normalized.match_is_current(board, FileHashes())
    assert [j['status'] for j in generate()['jobs']] == ['current'] * 4
    (media / 'board_explorer.html').unlink()
    assert generate()['jobs'][-1]['status'] == 'ran'
    assert (media / 'board_explorer.html').is_file()
    pcb = base / 'original_converted/working.kicad_pcb'
    pcb.write_text(pcb.read_text() + '\n')
    changed = generate()
    assert not changed['failures'] and changed['jobs'][0]['status'] == 'ran'
    assert (board / WORK / 'data/kicad_file.kicad_pcb').read_bytes() == pcb.read_bytes()


def test_missing_inputs_skip_only_the_affected_boards(tmp_path):
    missing, unconverted, incomplete, good = [
        board_fixture(tmp_path, name) for name in ['missing', 'unconverted', 'incomplete', 'good']]
    for board in [missing, unconverted]:
        (board/'oomp_normalized/original_converted/working.kicad_pcb').unlink()
    (unconverted/'oomp_normalized/original/working.brd').touch()
    (incomplete/'oomp_normalized/original_converted/working.kicad_sch').write_text(
        '(kicad_sch (sheet (property "Sheetfile" "missing.kicad_sch")))')
    cache = tmp_path / 'cache'
    save_json(cache/missing.name/'jobs.json', {'extract': {'error': 'previous failure'}})
    graph = ProjectStages(cache).make(['extract'])
    result = run_queue([missing, unconverted, incomplete, good], graph, cache, seed=1)
    assert not result['failures'] and not result['blocked'] and not result['pending']
    assert len(result['skipped']) == 3
    reasons = {job['project']: job['reason'][0] for job in result['skipped']}
    assert 'No source' in reasons[missing.name]
    assert 'action_convert_only' in reasons[unconverted.name]
    assert 'missing.kicad_sch' in reasons[incomplete.name]
    assert 'error' not in load_json(cache/missing.name/'jobs.json')['extract']
    assert [job['stage'] for job in result['jobs'] if job['status'] == 'ran'] == ['extract', 'manifest']


def test_publication_refuses_a_locally_edited_match(tmp_path):
    board = board_fixture(tmp_path, 'edited')
    cache = tmp_path / 'cache'
    graph = ProjectStages(cache).make(['match'])
    assert not run_queue([board], graph, cache, seed=1)['failures']
    matches = board / 'oomp_normalized/oomp/matches.json'
    matches.write_text('manual edits')
    report = run_queue([board], graph, cache, seed=1, force=['manifest'])
    failure, = report['failures']
    assert failure['stage'] == 'manifest' and 'local changes' in failure['error']
    assert matches.read_text() == 'manual edits'
