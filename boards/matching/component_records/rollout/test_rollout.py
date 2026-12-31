"""Use isolated scratch trees. Never launch production or Git."""
from pathlib import Path
import json
import pytest

from boards.matching.component_records.rollout import working as w, compatibility as compat
from boards.matching.component_records.rollout import uncompress


@pytest.fixture
def sample(tmp_path, monkeypatch):
    for module in (w, uncompress):
        monkeypatch.setattr(module,'ROOT',tmp_path)
        monkeypatch.setattr(module,'AREA',tmp_path/'component_rollout')
    row=dict(id='oomp_project_github_example',verified='run-abcdefgh',files=2,bytes=1234)
    b=tmp_path/'parts'/row['id']
    cfg=tmp_path/'config/part_details'/row['id']
    for path in ('working.yaml','original/source_manifest.yaml'):
        w.put(cfg/path, 'fixture: true\n')
    g=b/'data_not_in_git'/row['verified']/w.GEN
    entries=[]
    for i in range(2):
        ref='C'+str(i+1)
        entry=dict(reference=ref, schematic={'units':[]},
                   pcb=dict(value='10uF',library_id='0603',position={'x':i},pads=[dict(number='1',net=str(i))],
                            size=dict(pads_local={'width':1.0},pads_placed={'x':i})),
                   oomp=dict(status='matched',oomp_id='cap'),generated_directory='components/'+ref)
        entries.append(entry)
        src=g/entry['generated_directory']
        w.put(src/'component.yaml',w.emit(entry))
        w.put(src/'component.json',entry)
        w.put(src/'oomp/working.yaml','id: cap\n')
    w.put(g/'components/C1/manual.md','notes')
    w.put(g/'generated_manifest.json',dict(generated_by=w.GENERATOR,component_directories=['C1','C2']))
    w.put(g/'project.json',dict(components=entries))
    row['sha']=w.digest(g/'project.json')
    w.put(b/'oomp_normalized/oomp/matches.json',dict(analysis_sha256=row['sha'],references={
        e['reference']:e['oomp'] for e in entries}))
    w.put(w.AREA/'plan.json',[row])
    return row,g


def test_resume_after_swap_and_preserve_extras(sample, monkeypatch):
    row,g=sample
    def fail(*args):
        raise RuntimeError('simulated shutdown')
    with monkeypatch.context() as change:
        change.setattr(w,'purge',fail)
        assert w.migrate(row)['error']=='simulated shutdown'
    assert (g/w.MARK).exists()
    result=w.migrate(row)
    assert result['status']=='ok' and result['inherited']==1
    assert w.read_component(g/'components/C2.yaml')['pcb']['pads'][0]['net']=='1'
    assert (g/w.OLD/'C1/manual.md').read_text()=='notes'
    assert w.digest(g/'project.json')==row['sha']
    assert w.migrate(row)['status']=='already'
    assert w.saved(row)


def test_changed_component_held(sample):
    row,g=sample
    w.put(g/'components/C2/component.json',{'reference':'altered'})
    assert 'Changed legacy component' in w.migrate(row)['error']
    assert (g/'components/C2/component.json').is_file()
    assert not w.saved(row)


def test_preview_and_stop(sample):
    row,g=sample
    assert w.main(['--stop'])==0
    assert w.main(['--dry-run'])==0
    assert (w.AREA/'stop').exists()
    assert not (g/w.NEW).exists()


def test_compatibility_is_specific():
    before={str(compat.ROOT/k):old for k,(old,new) in compat.INPUTS.items() if old}
    now={str(compat.ROOT/k):new for k,(old,new) in compat.INPUTS.items()}
    assert compat.export_only('match',before,now)
    assert not compat.export_only('match',before,dict(now,other='changed'))
    assert not compat.export_only('extract',before,now)
    assert not compat.export_only('match',{},now)
