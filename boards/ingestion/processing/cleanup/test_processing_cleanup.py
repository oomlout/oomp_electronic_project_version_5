import pytest

from boards.ingestion.processing.cleanup import working as w
from boards.functional_blocks.catalogue.ledger.working import put


@pytest.fixture
def case(tmp_path):
    board = tmp_path / 'parts/oomp_project_github_fixture'
    scratch = board / 'data_not_in_git'
    area = tmp_path / 'processing/match'
    run = scratch / 'run-abcd1234'
    norm = board / 'oomp_normalized'
    cache = run / 'cache/workbook'
    data = run / 'workbook/data'
    project = data / 'generated_data/project.json'
    extracted = cache / 'extracted.json'
    pcb = norm / 'original_converted/working.kicad_pcb'
    for path in (project, extracted, data / 'generated_data/project.yaml', pcb, data / 'kicad_file.kicad_pcb'):
        put(path, 'test' * 40000)
    put(cache / 'jobs.json', dict(extract=dict(completed_at=1), match=dict(
        completed_at=2, inputs={str(extracted): w.digest(extracted)})))
    put(run / 'build_result.json', dict(failures=[], pending=0, blocked=[], skipped=[],
        jobs=[dict(stage=s, status='ran') for s in ('extract', 'match')]))
    report = norm / 'oomp/matches.json'
    put(report, dict(analysis_sha256=w.digest(project), pcb_sha256=w.digest(pcb)))
    files = {}
    for name in ('part_counts.json', 'unmatched_parts.json'):
        put(norm / 'presentation' / name, {})
        files[name] = w.digest(norm / 'presentation' / name)
    put(scratch / 'published_sha256.json', dict(oomp={'matches.json': w.digest(report)},
        original_converted={pcb.name: w.digest(pcb)}, presentation=files))
    record = dict(id=board.name, phase='match', key='abcdef123456', status='ok',
                  started='START', finished='END', matches=w.digest(report))
    put(area / 'abcdef123456.json', record)
    put(area / 'abcdef123456.log', f'START\nWorking files: {run}\n')
    return (tmp_path, area, record), project


def test_preview_and_resume(case):
    args, project = case
    run = project.parents[3]
    stage = run / 'publish/oomp'
    stage.mkdir(parents=True)
    put(run / 'previous/notes', 'keep')
    before = w.digest(project)
    assert w.clean(*args, preview=True) > 0
    assert stage.is_dir()
    assert not (args[1].parent / 'cleanup').exists()
    assert w.clean(*args) == 2
    assert w.digest(project) == before
    assert not stage.exists()
    assert (run / 'previous/notes').read_text() == 'keep'
    assert w.clean(*args) is None


def test_failed_or_edited(case):
    args, project = case
    assert w.clean(*args[:2], dict(args[2], status='error')) is None
    put(project, 'manual')
    with pytest.raises(ValueError, match='Changed workbook'):
        w.clean(*args)
    assert project.read_text() == 'manual'


def test_wrong_path(case):
    args, project = case
    put(args[1] / 'abcdef123456.log', f'START\nWorking files: {args[0]}\n')
    with pytest.raises(ValueError, match='Unexpected run'):
        w.clean(*args)
