import json

import pytest
from PIL import Image

import action_run_normalized_eagle as runner
import kicad_agents.oomp_assembly as assembly


def test_render_requires_prepared_scene(tmp_path):
    scratch = tmp_path/'data_not_in_git'
    scratch.mkdir()
    with pytest.raises(ValueError, match='Prepared Blender scene missing'):
        runner.render_prepared_scene(tmp_path, scratch)


def test_render_uses_saved_scene_and_publishes_image(tmp_path, monkeypatch):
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
