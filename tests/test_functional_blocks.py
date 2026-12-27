"""Pilot integration checks use saved CAD and do not run conversion or rendering."""
import csv
from collections import Counter
import json
import pytest
from boards.functional_blocks.common.working import ROOT, CONFIG, LIB, REPORT, read
from boards.functional_blocks.analysis.working import analyze
from boards.functional_blocks.working import load, PILOTS, verify
from boards.functional_blocks.library.working import build


@pytest.fixture(scope='module')
def pilots():
    return load()


def test_published_artifacts(pilots):
    verify(pilots,build(pilots,write=False))
    instances=read(LIB/'index.yaml')['instances']
    assert sum(b['short'] in PILOTS for b in instances)==35
    assert len(instances)==65


def test_survey():
    with (REPORT/'survey.csv').open(encoding='utf-8',newline='') as f:
        rows=list(csv.DictReader(f))
    stats=read(REPORT/'survey.yaml')
    assert len(rows)==len({r['id'] for r in rows})==stats['projects']
    assert {r['id'] for r in rows}=={p.name for p in (ROOT/'parts').glob('oomp_project_*')}
    assert sum(int(r['bom']) for r in rows)==stats['physical_rows']
    assert Counter(s for row in rows for s in row['motifs'].split())==stats['motifs']
    assert Counter(s for row in rows for s in row['candidates'].split())==stats['candidates']


def test_design_and_geometry(pilots):
    def signature(i,j):
        return pilots[i][0]['blocks'][j]['signatures']
    for a,b,j in [(0,1,3),(2,3,4)]:
        assert signature(a,j)['circuit']==signature(b,j)['circuit']
        assert signature(a,j)['placement']!=signature(b,j)['placement']
        assert pilots[a][0]['blocks'][j]['design_id']==pilots[b][0]['blocks'][j]['design_id']
    assert signature(0,3)['topology']==signature(4,3)['topology']
    assert signature(0,3)['selection']!=signature(4,3)['selection']
    assert signature(2,1)['circuit']!=signature(3,1)['circuit']
    assert signature(2,1)['resistor_symmetric']==signature(3,1)['resistor_symmetric']


def test_partition_and_ports(pilots):
    total=Counter()
    for d,*_ in pilots[:5]:
        total.update(c['physical_bom'] for c in d['components'].values())
        lookup={b['id']:b for b in d['blocks']}
        for e in d['diagram_links']:
            a,b=e['nodes']
            for n in e['nets']:
                assert a in lookup[b]['ports'][n]
                assert b in lookup[a]['ports'][n]
        terminals=[t for b in d['blocks'] for g in b['terminals'].values() for t in g]
        assert len(set(terminals))==len(terminals)
    assert total=={True:90,False:11}
    led,mode=pilots[4][0]['blocks'][4:]
    assert led['units']['R1']==['A'] and mode['units']['R1']==['B','C','D']


def test_reject_duplicate_and_false_edge():
    board=dict(short=PILOTS[0],owner='SparkFun',id=read(LIB/'index.yaml')['instances'][0]['project_id'])
    spec=read(CONFIG/'pilots.yaml')[board['short']]
    spec['edges'][0].append('GHOST_NET')
    with pytest.raises(ValueError,match='GHOST_NET'):
        analyze(board,spec)
    spec['nodes'][1][2]+=' U1'
    with pytest.raises(ValueError,match='partition'):
        analyze(board,spec)


def test_sensor_wave(pilots):
    from boards.functional_blocks.working import WAVE_A
    from boards.functional_blocks.nested.working import children
    from boards.functional_blocks.evidence.working import audit
    from mcp_server.functions.search_functional_blocks.working import working as search
    from copy import deepcopy
    boards={d['short']:d for d,*_ in pilots}
    assert list(boards)==PILOTS+WAVE_A
    assert [boards[k]['routing']['terminals'] for k in WAVE_A]==[64,49,47,42,48]
    for k in WAVE_A:
        d=boards[k]
        assert len(d['blocks'])==6
        assert len(d['routing']['routes'])>0
        assert sum(len(v['terminals']) for v in d['routing']['routes'].values())+len(d['routing']['unassigned_net'])==d['routing']['terminals']
        for e in d['diagram_links']:
            for node in e['nodes']:
                assert set(e['nets'])<=set(d['blocks'][int(node[1:])-1]['terminals'])
    a=boards['a1aca7']
    assert a['evidence']['reference_aliases']=={'PWRLED':'PWRLED0','ADDR':'ADDR0','I2CPU':'I2CPU0'}
    assert a['routing']['routes']['Net-(D1-PadA)']['pcb']=='N$3'
    assert [n['module'] for n in children(a['blocks'][0],a['components'])]==['pinout_stemma_qt_qwiic']*2+['pinout_header']
    assert a['components']['J5']['candidate_id'] and not a['components']['J5']['oomp_id']
    assert not a['components']['U1']['candidate_id']
    for i in (1,3):
        assert boards['6afc22']['blocks'][i]['part_id']==boards['d42e21']['blocks'][i]['part_id']
    x,y=boards['0c4fe4'],boards['fc6419']
    assert 'U1.6' in x['blocks'][1]['terminals']['~{CSB}']
    assert 'U1.6' in y['blocks'][1]['terminals']['VDD']
    assert [a['part_id']==b['part_id'] for a,b in zip(x['blocks'],y['blocks'])]==[False,False,True,True,True,False]
    assert all(x['blocks'][n]['layout']!=y['blocks'][n]['layout'] for n in (2,3,4))
    # Additional circuit occurrences must not change the original example bindings.
    for filters in [dict(query='BMP384', category='analog'),dict(part=x['blocks'][3]['part_id'])]:
        hits=search(**filters,limit=50)
        all_rows=[r for offset in range(0,hits['total'],50)
                  for r in search(**filters,limit=50,offset=offset)['items']]
        assert len(all_rows)==hits['total']
        assert sorted(r['board'] for r in all_rows if r['board'] in boards)==['0c4fe4','fc6419']
    assert search(board='fc6419')['total']==6
    assert search(pattern='board_pattern_sensor_breakout_i2c')['total']>=30
    data,_,_,signals,pads=pilots[5]
    corrupted=deepcopy(pads)
    corrupted['C1'][0]['net']='WRONG'
    with pytest.raises(ValueError,match='split net|terminal mismatch'):
        audit(data['components'],corrupted,signals)


def test_wave_a_proposal_evidence(pilots):
    from boards.functional_blocks.working import WAVE_A
    from boards.functional_blocks.common.working import digest
    from boards.functional_blocks.web.working import pack
    import csv
    wave=REPORT/'harvest/wave_a'
    with (REPORT/'sensor_harvest_candidates.csv').open(encoding='utf-8-sig') as f:
        assert [row['short'] for row in csv.DictReader(f) if row['proposed_stage']=='first review']==WAVE_A
    records=read(LIB/'index.yaml')['instances']
    seen={b['part'] for b in records if b['short'] in PILOTS}
    assert len(seen)==30
    assert len({b['part'] for b in records}-seen)==22
    assert len([b for b in records if b['short'] in WAVE_A])==30
    for result in pilots[5:]:
        d,base,cad,signals,pads=result
        k=d['short']
        packet=wave/k
        n=read(packet/'notes.yaml')
        proposed=read(packet/'proposal.yaml')[k]
        assert n['project_id']==d['project_id'] and n['elapsed_seconds']>0
        assert n['evidence'] and n['attempts'] and n['lessons']
        if n.get('proposal_sha256'):
            assert n['proposal_sha256']==digest(packet/'proposal.yaml')
        _,examples=pack(result)
        for node,b,x in zip(proposed['nodes'],d['blocks'],examples,strict=True):
            assert node[2].split()==[b['primary'],*b['supporting']]
            assert b['part_id']==x['part']
            assert x['items'] and x['image']
            left,top,right,bottom=x['bounds']
            for c in x['items']:
                assert all(left<=u<=right and top<=v<=bottom for u,v in c['schematic'])
        assert sum(r['segments'] for r in d['routing']['routes'].values())==sum(f['kind']=='segment' for items in signals.values() for f in items)
        assert sum(r['vias'] for r in d['routing']['routes'].values())==sum(f['kind']=='via' for items in signals.values() for f in items)
    for i in (0,3,4):
        assert pilots[6][0]['blocks'][i]['part_id']==pilots[9][0]['blocks'][i]['part_id']
