import os

import pytest

from kicad_agents.work_queue import save_json
from . import lifecycle
from .working import GEN, PROJECT, OWNER, inventory, published, retire, scratch_for


@pytest.fixture
def board(tmp_path):
    board = tmp_path/'parts/oomp_project_github_demo'
    (board/'data_not_in_git').mkdir(parents=True)
    return board


def test_handoff_without_success(board):
    scratch = scratch_for(board)
    first = lifecycle.start(board,scratch)
    save_json(first/'cache/workbook/jobs.json',{})
    save_json(first/PROJECT,{'partial':True})
    second = lifecycle.start(board,scratch)
    assert list(scratch.glob('run-*')) == [second]
    assert not first.exists()
    lifecycle.finish(board,second,'convert')
    assert not list(scratch.glob('run-*'))


def test_superseded_ownership_and_notes(board):
    from boards.ingestion.processing.cleanup.working import digest
    scratch = scratch_for(board)
    old = scratch/'run-12345678'
    save_json(old/GEN/'generated_manifest.json',{'generated_by':OWNER})
    save_json(old/PROJECT,{'old':True})
    note = old/GEN/'COMPONENT_REVIEW.md'
    note.write_text('Review this connector')
    main = scratch/'run-abcdefgh'
    save_json(main/PROJECT,{'valid':True})
    report = board/'oomp_normalized/oomp/matches.json'
    save_json(report,{'analysis_sha256':digest(main/PROJECT)})
    save_json(scratch/'published_sha256.json',{'oomp':{'matches.json':digest(report)}})
    outside = scratch/'run-manual'
    save_json(outside/'notes.json',{})
    render = scratch/'render-12345678'
    save_json(render/'keep.json',{})
    newer = scratch/'run-99999999'
    save_json(newer/PROJECT,{'different':True})
    assert published(board)==main
    assert old.name in retire(board,main,True)['removed']
    assert note.is_file() and not (scratch/'review_notes').exists()
    assert old.name in retire(board,main)['removed']
    assert published(board)==main and not old.exists()
    assert next((scratch/'review_notes').glob('*.md')).read_text()=='Review this connector'
    assert outside.exists() and render.exists() and newer.exists()
    save_json(report,{'analysis_sha256':'changed'})
    with pytest.raises(ValueError,match='publication'):
        published(board)


def test_edited_and_unknown_files_survive(board):
    scratch = scratch_for(board)
    main = scratch/'run-abcdefgh'
    other = scratch/'run-aabbbccc'
    save_json(main/PROJECT,{})
    save_json(other/'previous/oomp/matches.json',{})
    (other/'publish').mkdir()
    when = (main/PROJECT).stat().st_mtime_ns+10000000000
    os.utime(other/'previous/oomp/matches.json',ns=(when,when))
    assert other.name in retire(board,main)['held']
    assert (other/'previous/oomp/matches.json').is_file()
    with pytest.raises(ValueError):
        retire(board,board.parent)


def test_indirect_folder_survives(board,tmp_path):
    run = scratch_for(board)/'run-abcdefgh'
    run.mkdir()
    target = tmp_path/'untouched'
    target.mkdir()
    save_json(target/'keep.json',{})
    try:
        (run/'link').symlink_to(target,target_is_directory=True)
    except OSError:
        if os.name != 'nt':
            raise
        import _winapi
        _winapi.CreateJunction(str(target),str(run/'link'))
    with pytest.raises(ValueError,match='Indirect'):
        inventory(run)
    assert (target/'keep.json').is_file()


def test_latest_published_even_if_new_attempt_has_identical_bytes(board):
    from boards.ingestion.processing.cleanup.working import digest
    scratch = scratch_for(board)
    previous = scratch/'analysis'
    active = scratch/'run-abcxyz12'
    for path in (previous,active):
        save_json(path/PROJECT,{'same':True})
    save_json(active/'.processing',dict(board=board.name,run=active.name))
    report = board/'oomp_normalized/oomp/matches.json'
    save_json(report,{'analysis_sha256':digest(previous/PROJECT)})
    ledger = scratch/'published_sha256.json'
    expected = {'oomp':{'matches.json':digest(report)}}
    save_json(ledger,expected)
    assert published(board)==previous
    save_json(ledger,dict(expected,analysis_run=active.name))
    assert published(board)==active


def test_conversion_only_retire_empty_published_stage(board):
    from .sweep import sweep
    scratch = scratch_for(board)
    old = scratch/'run-abcd1234'
    (old/'previous').mkdir(parents=True)
    (old/'publish').mkdir()
    latest = scratch/'run-01234567'
    (latest/'publish/original_converted').mkdir(parents=True)
    assert sweep(board,True)['removed']=={old.name:0}
    assert old.exists()
    assert sweep(board,False)['removed']=={old.name:0}
    assert latest.is_dir() and not old.exists()


def test_stopped_conversion_only_when_every_file_is_accounted_for(board):
    scratch = scratch_for(board)
    run = scratch/'run-12345678'
    stage = run/'publish/original_converted'
    norm = board/'oomp_normalized'
    save_json(stage/'working.kicad_pcb','original')
    save_json(norm/'original/working.kicad_pcb','original')
    save_json(norm/'original_converted/working.kicad_pcb','converted')
    save_json(stage/'notes.txt','unpublished')
    main = scratch/'analysis'
    save_json(main/PROJECT,{})
    assert run.name in retire(board,main)['held']
    save_json(norm/'original/notes.txt','unpublished')
    assert run.name in retire(board,main)['removed']
