import json

from pathlib import Path

import pytest
from PIL import Image

import action_run_normalized_eagle as runner
import kicad_agents.oomp_assembly as assembly
from kicad_agents.normalized_readme import board_images


def test_readme_orders_available_views_and_avoids_duplicate_drawings(tmp_path):
    images = tmp_path/'images'
    drawings = tmp_path/'data/generated_data/src'
    assert board_images(tmp_path) == []
    images.mkdir()
    drawings.mkdir(parents=True)
    for name in ('pcb_3d_populated.png', 'pcb_isometric.png', 'pcb_front.png', 'pcb_back.png'):
        (images/name).write_bytes(name.encode())
    (images/'pcb_studio.png').touch()
    (drawings/'board_pins_bottom.png').write_bytes(b'pcb_back.png')
    (drawings/'board_mechanical_300.png').write_bytes(b'preview')
    fallback = '\n'.join(board_images(tmp_path))
    assert fallback.index('pcb_3d_populated.png') < fallback.index('pcb_front.png') < fallback.index('pcb_isometric.png')
    assert 'board_mechanical_300.png' in fallback and 'pcb_studio.png' not in fallback
    assert 'board_pins_bottom.png' not in fallback

    (images/'pcb_studio.png').write_bytes(b'studio')
    (drawings/'board.png').write_bytes(b'pcb_front.png')
    (drawings/'board_pins.png').write_bytes(b'pins')
    (drawings/'board_mechanical.png').write_bytes(b'mechanical')
    gallery = '\n'.join(board_images(tmp_path))
    assert gallery.index('pcb_studio.png') < gallery.index('/board.png') < gallery.index('pcb_3d_populated.png')
    assert 'pcb_front.png' not in gallery and '_300.png' not in gallery
    assert 'board_pins.png' in gallery and 'board_mechanical.png' in gallery


def matched_board(board):
    normalized = board/'oomp_normalized'
    pcb = normalized/'original_converted/working.kicad_pcb'
    pcb.parent.mkdir(parents=True)
    pcb.write_text('PCB')
    analysis = board/'data_not_in_git/run-match/workbook/data/generated_data/project.json'
    runner.save_json(analysis, {'components': []})
    runner.save_json(normalized/'original/source_manifest.yaml', {'format': 'kicad', 'upstream_design': 'Fixture'})
    runner.save_json(normalized/'presentation/part_counts.json', {'non_physical_symbol_count': 0, 'pcb_footprint_count': 0})
    runner.save_json(normalized/'presentation/unmatched_parts.json', {'components': []})
    runner.save_json(normalized/'oomp/matches.json', {
        'pcb_sha256': runner.checksum(pcb), 'analysis_sha256': runner.checksum(analysis), 'references': {}})
    return pcb, analysis


def test_readme_links_only_the_matching_holder_revision(tmp_path):
    repo = 'https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5'
    prefix = 'oomp_project_github_adafruit_adafruit_ina219_current_sensor_pcb_adafruit_ina219_'
    holder = 'oobb_part_holder_electronic_breakout_sensor_electrical_current_voltage_ina219_stemma_qt_adafruit_904'
    for revision, link in [
        ('stemma_qt_current', f'[3D-printable OOBB holder]({repo}/tree/main/parts/{holder}/)'),
        ('cur_power_monitor_current', f'[OOBB holder catalogue]({repo})'),
    ]:
        board = tmp_path / (prefix + revision)
        matched_board(board)
        runner.run_action(board, 'readme')
        readme = (board/'README.md').read_text(encoding='utf-8')
        assert link in readme.splitlines()[2]
        assert readme.count(repo) == 1


@pytest.mark.parametrize('missing', ['pcb', 'matches', 'analysis', 'changed'])
def test_render_skips_unavailable_setup_inputs(tmp_path, monkeypatch, missing):
    pcb, analysis = matched_board(tmp_path)
    monkeypatch.setattr(runner, 'ensure_components', lambda: tmp_path/'parts')
    (tmp_path/'parts').mkdir()
    if missing == 'changed':
        pcb.write_text('changed')
    else:
        files = {'pcb': pcb, 'matches': tmp_path/'oomp_normalized/oomp/matches.json', 'analysis': analysis}
        files[missing].unlink()
    assert runner.run_action(tmp_path, 'render') == 'skipped'
    assert not list((tmp_path/'data_not_in_git').glob('render-*'))
    assert not (tmp_path/'README.md').exists()


def test_render_queue_prepares_missing_scene_then_reuses_it(tmp_path, monkeypatch, capsys):
    skipped = tmp_path/'parts/oomp_project_a'
    skipped.mkdir(parents=True)
    board = tmp_path/'parts/oomp_project_b'
    pcb, analysis = matched_board(board)
    monkeypatch.setattr(runner, 'ensure_components', lambda: tmp_path/'parts')
    monkeypatch.setattr(runner, 'blender_executable', lambda: 'blender')
    calls = []

    def export(work, models, cache):
        assert (work/'data/kicad_file.kicad_pcb').read_bytes() == pcb.read_bytes()
        assert (work/'data/generated_data/project.json').read_bytes() == analysis.read_bytes()
        cache.mkdir()
        (cache/'assembly.glb').write_bytes(b'assembly')
        runner.save_json(work/'data/blender/coverage.json', {'placements': [], 'counts': {'placed': 0}})
        calls.append('assembly')

    def blender(command, timeout):
        if '--save-scene' in command:
            assert Path(command[-4]).read_bytes() == b'assembly'
            Path(command[-2]).write_bytes(b'scene')
            calls.append('setup')
        else:
            assert Path(command[2]).read_bytes() == b'scene'
            Image.new('RGB', (2, 2)).save(command[command.index('-o') + 1] + '0001.png')
            calls.append('render')

    monkeypatch.setattr(assembly, 'export_assembly', export)
    monkeypatch.setattr(assembly, 'run_checked', blender)
    assert runner.logged_queue([skipped, board], 'render') == 0
    assert '1 completed, 1 skipped, 0 failed' in capsys.readouterr().out
    assert 'working.kicad_pcb' in next((skipped/'log').glob('*.log')).read_text(encoding='utf-8')
    presentation = board/'oomp_normalized/presentation'
    assert (presentation/'coverage.json').is_file()
    assert (presentation/'images/pcb_studio.png').is_file()
    assert (board/'data_not_in_git/studio.blend').read_bytes() == b'scene'
    readme = board/'README.md'
    first = readme.read_text(encoding='utf-8')
    assert '](oomp_normalized/presentation/images/pcb_studio.png)' in first
    assert 'placed 0 component models' in first
    assert 'Board explorer' not in first
    (presentation/'board_explorer.html').write_text('explorer')
    runs = list((board/'data_not_in_git').glob('render-*'))
    assert runner.run_action(board, 'render') == 'current'
    assert calls == ['assembly', 'setup', 'render']
    assert list((board/'data_not_in_git').glob('render-*')) == runs
    refreshed = readme.read_text(encoding='utf-8')
    assert '[Board explorer on GitHub](https://github.com/' in refreshed
    assert '/oomp_normalized/presentation/board_explorer.html)' in refreshed
    assert '](oomp_normalized/presentation/images/pcb_studio.png)' in refreshed
    ledger = runner.load_json(board/'data_not_in_git/published_sha256.json')
    assert ledger['README.md'] == runner.checksum(readme)
    assert ledger['presentation']['images/pcb_studio.png'] == runner.checksum(presentation/'images/pcb_studio.png')
    runner.run_action(board, 'readme')
    assert readme.read_text(encoding='utf-8') == refreshed
    (presentation/'images/pcb_studio.png').unlink()
    runner.run_action(board, 'render')
    assert calls == ['assembly', 'setup', 'render', 'render']
    assert runner.run_action(board, 'render') == 'current'
    (presentation/'images/pcb_studio.png').write_bytes(b'')
    runner.run_action(board, 'render')
    assert calls == ['assembly', 'setup', 'render', 'render', 'render']
    pcb.write_text('changed')
    assert runner.run_action(board, 'render') == 'skipped'
    assert len(calls) == 5


def test_render_uses_saved_scene_and_publishes_image(tmp_path, monkeypatch, capsys):
    scratch = tmp_path/'data_not_in_git'
    scratch.mkdir()
    scene = scratch/'studio.blend'
    scene.write_bytes(b'prepared')
    presentation = tmp_path/'oomp_normalized/presentation'
    presentation.mkdir(parents=True)
    (presentation/'other.txt').write_text('keep')
    (scratch/'published_sha256.json').write_text(json.dumps({'presentation': runner.inventory(presentation)}))
    calls = []

    def blender(command, timeout):
        calls.append(command)
        output = command[command.index('-o') + 1]
        Image.new('RGB', (2, 2)).save(output + '0001.png')

    monkeypatch.setattr(runner, 'blender_executable', lambda: 'blender')
    monkeypatch.setattr(assembly, 'run_checked', blender)
    runner.render_prepared_scene(tmp_path, scratch)
    assert len(calls) == 1
    assert str(scene) in calls[0]
    assert '--python' not in calls[0]
    assert (presentation/'images/pcb_studio.png').is_file()
    assert (presentation/'other.txt').read_text() == 'keep'
    assert 'Skipped README refresh | missing original/source_manifest.yaml' in capsys.readouterr().out
    assert runner.run_action(tmp_path, 'render') == 'current'
    assert len(calls) == 1
    scene.write_bytes(b'edited scene')
    runner.run_action(tmp_path, 'render')
    assert len(calls) == 2


def test_render_changes_and_retry(tmp_path, monkeypatch):
    board = tmp_path/'board'
    pcb, analysis = matched_board(board)
    scratch = board/'data_not_in_git'
    report = board/'oomp_normalized/oomp/matches.json'
    image = board/'oomp_normalized/presentation/images/pcb_studio.png'
    metadata = runner.load_json(report)
    item = {'status': 'matched', 'accepted': True, 'oomp_id': 'part_a', 'reasons': ['verified']}
    metadata['references'] = {'U1': item}

    def save_matches():
        runner.save_json(analysis, {'components': [{'reference': 'U1', 'pcb': {'uuid': '1'}, 'oomp': item}]})
        metadata['analysis_sha256'] = runner.checksum(analysis)
        runner.save_json(report, metadata)

    save_matches()
    monkeypatch.setattr(runner, 'ROOT', tmp_path)
    monkeypatch.setattr(runner, 'ensure_components', lambda: tmp_path/'parts')
    monkeypatch.setattr(runner, 'blender_executable', lambda: 'blender')
    style = tmp_path/'styles/blender_studio.json'
    runner.save_json(style, {'samples': 4})
    (tmp_path/'kicad_agents').mkdir()
    (tmp_path/'kicad_agents/blender_studio.py').write_text('studio')
    part = tmp_path/'parts/part_a/data/kicad/machine_solder'
    part.mkdir(parents=True)
    (part/'part_a.kicad_mod').write_text('(footprint "part_a" (model "part.step"))')
    model = part/'part.step'
    calls = []

    def export(work, models, cache):
        calls.append('export')
        cache.mkdir()
        (cache/'assembly.glb').write_bytes(b'glb')
        runner.save_json(work/'data/blender/coverage.json', {'placements': [], 'counts': {'placed': 0}})

    def blender(command, timeout):
        if '--save-scene' in command:
            calls.append('setup')
            Path(command[-2]).write_bytes(b'scene')
        else:
            calls.append('render')
            Image.new('RGB', (2, 2)).save(command[command.index('-o') + 1] + '0001.png')

    monkeypatch.setattr(assembly, 'export_assembly', export)
    monkeypatch.setattr(assembly, 'run_checked', blender)
    runner.run_action(board, 'render')
    assert calls == ['export', 'setup', 'render']
    calls.clear()
    (tmp_path/'parts/unrelated.step').write_bytes(b'unrelated')
    pcb.touch()
    item['reasons'] = ['reviewed again']
    save_matches()
    assert runner.run_action(board, 'render') == 'current'
    assert calls == []
    assert 'reviewed again' in (board/'README.md').read_text(encoding='utf-8')

    runner.save_json(style, {'samples': 8})
    runner.run_action(board, 'render')
    assert calls == ['setup', 'render']
    calls.clear()
    for change in (b'newly available', b'updated model'):
        model.write_bytes(change)
        runner.run_action(board, 'render')
        assert calls == ['export', 'setup', 'render']
        calls.clear()
    item['oomp_id'] = 'part_b'
    save_matches()
    runner.run_action(board, 'render')
    assert calls == ['export', 'setup', 'render']
    calls.clear()
    model.write_bytes(b'no longer used')
    assert runner.run_action(board, 'render') == 'current'
    assert not calls

    old_png = image.read_bytes()
    (scratch/'studio.blend').write_bytes(b'edited scene')
    def fail(command, timeout):
        raise RuntimeError('interrupted')
    monkeypatch.setattr(assembly, 'run_checked', fail)
    with pytest.raises(RuntimeError, match='interrupted'):
        runner.run_action(board, 'render')
    assert image.read_bytes() == old_png
    assert 'image' not in runner.load_json(scratch/'render_state.json')
    monkeypatch.setattr(assembly, 'run_checked', blender)
    runner.run_action(board, 'render')
    assert calls == ['render']


def test_adopt_existing_render_without_launching_tools(tmp_path, monkeypatch):
    board = tmp_path/'board'
    pcb, _ = matched_board(board)
    scratch = board/'data_not_in_git'
    media = board/'oomp_normalized/presentation'
    monkeypatch.setattr(runner, 'ensure_components', lambda: tmp_path/'parts')
    (tmp_path/'parts').mkdir()
    monkeypatch.setattr(runner, 'blender_executable', lambda: 'blender')
    monkeypatch.setattr(assembly, 'run_checked', lambda *_: pytest.fail('unexpected external tool'))
    monkeypatch.setattr(assembly, 'export_assembly', lambda *_: pytest.fail('unexpected export'))
    runner.save_json(media/'coverage.json', {
        'board_sha256': runner.checksum(pcb), 'placements': [], 'counts': {'placed': 0}})
    (scratch/'studio.blend').write_bytes(b'existing')
    (media/'images').mkdir()
    image = media/'images/pcb_studio.png'
    Image.new('RGB', (2, 2)).save(image)
    runner.save_json(scratch/'published_sha256.json', {'presentation': runner.inventory(media)})
    assert runner.run_action(board, 'render') == 'current'
    checkpoint = scratch/'render_state.json'
    assert runner.load_json(checkpoint)['image'] == runner.checksum(image)
    assert not list(scratch.glob('render-*'))
    outputs = [checkpoint, image, board/'README.md', scratch/'published_sha256.json']
    timestamps = [path.stat().st_mtime_ns for path in outputs]
    assert runner.run_action(board, 'render') == 'current'
    assert timestamps == [path.stat().st_mtime_ns for path in outputs]


def test_match_publication_queues_only_changed_placements_and_survives_retry(tmp_path, monkeypatch):
    queue = runner.render_queue
    board = tmp_path/'parts/oomp_project_test'
    pcb, _ = matched_board(board)
    norm = board/'oomp_normalized'
    scratch = board/'data_not_in_git'
    report = norm/'oomp/matches.json'
    ledger = queue.ledger(board)
    runner.save_json(ledger, {group: runner.inventory(norm/group) for group in ('oomp', 'presentation')})
    monkeypatch.setattr(runner, 'ensure_components', lambda: tmp_path/'parts')
    monkeypatch.setattr(runner, 'blender_executable', lambda: 'blender')
    monkeypatch.setattr(runner, 'COMPONENT_INDEX', pcb)
    monkeypatch.setattr(runner, 'prepare_workbook', lambda b, run, src: run/'workbook')
    calls = []
    match = {'status': 'matched', 'accepted': True, 'oomp_id': 'part_a', 'reasons': ['reviewed']}

    def stages(work, run, models, mode):
        assert mode == 'match'
        data = work/'data'
        generated = data/'generated_data'
        runner.save_json(generated/'project.json', {
            'components': [{'reference': 'U1', 'pcb': {'uuid': '1'}, 'oomp': match}],
            'summary': {'non_physical_symbol_count': 0, 'pcb_footprint_count': 1}})
        runner.save_json(generated/'unmatched_parts.json', {'components': []})
        (data/'kicad_file.kicad_pcb').write_bytes(pcb.read_bytes())

    def export(work, models, cache):
        calls.append('assembly')
        cache.mkdir()
        (cache/'assembly.glb').write_bytes(b'assembly')
        runner.save_json(work/'data/blender/coverage.json', {'placements': [], 'counts': {'placed': 0}})

    def blender(command, timeout):
        if '--save-scene' in command:
            calls.append('setup')
            Path(command[-2]).write_bytes(b'scene')
        else:
            calls.append('render')
            if calls.count('render') == 1:
                raise RuntimeError('interrupted')
            Image.new('RGB', (2, 2)).save(command[command.index('-o') + 1] + '0001.png')

    monkeypatch.setattr(runner, 'run_stages', stages)
    monkeypatch.setattr(assembly, 'export_assembly', export)
    monkeypatch.setattr(assembly, 'run_checked', blender)
    runner.run_action(board, 'match', force=True)
    assert queue.partition([board]) == ([board], [])
    runner.run_action(board, 'match', force=True)
    assert not calls
    assert queue.partition([board])[0] == [board]
    readme = board/'README.md'
    manual = '<!-- square:start -->\nKeep this diagram\n<!-- square:end -->\nAuthored note'
    readme.write_text(runner.board_readme(norm/'original', norm, None) + manual, encoding='utf8')
    pcb.write_text('changed')
    assert runner.run_action(board, 'render') == 'skipped'
    assert queue.partition([board])[0] == [board]
    pcb.write_text('PCB')
    with pytest.raises(RuntimeError, match='interrupted'):
        runner.run_action(board, 'render')
    assert queue.partition([board])[0] == [board]
    runner.run_action(board, 'render')
    assert calls == ['assembly', 'setup', 'render', 'render']
    assert queue.partition([board]) == ([], [board])
    page = readme.read_text(encoding='utf8')
    assert manual in page and page.count('images/pcb_studio.png') == 1
    match['reasons'] = ['new explanation']
    runner.run_action(board, 'match', force=True)
    assert not queue.partition([board])[0]
    match['oomp_id'] = 'part_b'
    runner.run_action(board, 'match', force=True)
    assert queue.partition([board])[0] == [board]
    match['oomp_id'] = 'part_a'
    runner.run_action(board, 'match', force=True)
    assert not queue.partition([board])[0]
    match.update(status='unmatched', accepted=False)
    runner.run_action(board, 'match', force=True)
    assert queue.partition([board])[0] == [board]
    assert runner.load_json(report)['references']['U1']['accepted'] is False
