"""Frozen inventory, terminal ownership, legacy evidence, and board-independent checks."""
from collections import Counter
from copy import deepcopy
from pathlib import Path
import pytest
from boards.functional_blocks.catalogue.ledger.working import D,HERE,ROOT,inventory,load,read,put,digest,base
from boards.functional_blocks.catalogue.intake.working import routes,match_warning,inspect
from boards.functional_blocks.catalogue.partition.working import partition
from boards.functional_blocks.catalogue.publication.working import marked


def test_inventory():
    rows,old,missing=inventory()
    assert not missing and (len(rows),len(old))==(1873,10)
    assert Counter(x['batch'] for x in rows if x['wave']=='B')=={f'B{i:02d}':5 for i in range(1,5)}


def test_marked_region_and_write_once(tmp_path):
    f=tmp_path/'README.md'
    f.write_bytes(b'# human\r\n')
    put(f,marked(f,'one'))
    f.write_bytes(f.read_bytes()+b'personal notes\r\n')
    h=put(f,marked(f,'two'))
    mtime=f.stat().st_mtime_ns
    assert f.read_bytes().startswith(b'# human\r\n') and f.read_bytes().endswith(b'personal notes\r\n')
    assert h==put(f,marked(f,'two')) and mtime==f.stat().st_mtime_ns
    f.write_bytes(b'<!-- catalogue-blocks:start -->\nmanual material')
    with pytest.raises(ValueError):
        marked(f,'do not lose')


def test_nc_singleton_isolation_and_pitch():
    pad=dict(reference='K1',number='1',kind='pad')
    for count in (1,2):
        errors=[]
        routes({'unconnected-(K1-Pad1)':[dict(pad,number=str(n+1)) for n in range(count)]},errors)
        assert bool(errors)==(count==2)
    r={'oomp_id':'electronic_connector_easyc_1_25_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_gh_tf'}
    for pitch in (1,1.25):
        ps=[dict(number=str(i+1),position=[0,i*pitch]) for i in range(4)]
        assert bool(match_warning(dict(short='4bd1af'),'K1',r,ps))==(pitch==1)


@pytest.mark.parametrize('short',['abac98','18cbbd','a733a2','1c73f5','4c5606'])
def test_first_group(short):
    row=next(r for r in inventory()[0] if r['short']==short)
    decision=read(HERE/'decisions.yaml').get(short,{})
    d=partition(row,inspect(row),decision)
    assert not d['issues']
    expected={'abac98':42,'18cbbd':64,'a733a2':57,'1c73f5':50,'4c5606':31}
    pins=[(r,p['unit'],p['pin']) for r,c in d['components'].items() for p in c['pins'] if p['leaf']]
    assert len(set(pins))==len(pins)==expected[short]
    if short=='abac98':
        assert d['blocks'][2]['label']=='BME280' and d['evidence']['decision']['reference']=='U1'
    if short=='1c73f5':
        assert len({p['leaf'] for p in d['components']['Q2']['pins']})==2


def test_recoverable_interruption():
    import json
    events=[json.loads(line) for line in (D/'events.jsonl').read_bytes().splitlines()]
    stages=[e['stage'] for e in events if e['project_id']==events[0]['project_id']]
    i=stages.index('recovered')
    assert stages[i-1:i+4]==['analysis','recovered','leased','reused_analysis','checkpoint']


@pytest.mark.parametrize('short,role,refs',[
    ('256672','connector/header/auxiliary',{'J1'}),
    ('522cc1','communication/i2c/pullups',{'R1','R2','SJ1'}),
    ('468122','communication/can/split_termination',{'SW2','R10','R11','C1'}),
    ('32a0b8','communication/i2c/pullups',{'R1','R2'}),
    ('49c7e7','input/potentiometer',{'R1'}),
    ('f1c482','connector/package_adapter',{'Q1'}),
])
def test_reviewed_boundaries(short,role,refs):
    row=next(r for r in inventory()[0] if r['short']==short)
    d=partition(row,inspect(row),{})
    assert any(b['category_path']==role and {b['primary'],*b['supporting']}==refs for b in d['blocks'])
    if short=='f1c482':
        assert not d['components']['Q1']['oomp_id']


def test_overlay_refuses_disagreement():
    from boards.functional_blocks.catalogue.overlay.working import agreed
    pins={('P','1'),('P','2')}
    assert agreed({'SIG':pins},{'N1':pins},{'N2':pins})[('P','1')]=='SIG'
    for bad in [{'A':{('P','1')},'B':{('P','2')}},{'A':pins,'B':pins}]:
        with pytest.raises(ValueError):
            agreed({'N':pins},{'N':pins},bad)


@pytest.mark.parametrize('short',['daddf8','ed1169','73382d','8697da'])
def test_eagle_overlay_preserves_exports(short):
    row=next(r for r in inventory()[0] if r['short']==short)
    inputs=inspect(row)
    old=deepcopy(inputs[-1])
    d=partition(row,inputs,{})
    assert not d['issues'] and d['evidence']['source_overlay']['changes']
    assert inputs[-1]==old


def test_mirror_labels_and_mechanical_evidence():
    rows=inventory()[0]
    def run(short):
        row=next(r for r in rows if r['short']==short)
        return partition(row,inspect(row),{})
    d=run('64fa9f')
    assert ['P$1','P$2',1.0] in d['connector_map']['JP1']['separations_mm']
    assert ['P$1','P$2',0.5] in d['connector_map']['JP3']['separations_mm']
    assert run('52f4eb')['review_status']=='non-electrical'
    assert run('df9be8')['issues']



def test_connector_peer_names_are_not_net_identity():
    from boards.functional_blocks.catalogue.registry.working import peers
    def terminal(source):
        d=load(D/'analysis'/(source+'.json'))
        return peers(d)['Net-(JP1-Pad1)']
    assert terminal('892843')!=terminal('68a0ff')


def test_full_id_and_short_search_agree():
    from mcp_server.functions.search_functional_blocks.working import working as search
    d=load(D/'analysis/64fa9f.json')
    assert search(board=d['project_id'])==search(board=d['short'])
    assert search(board=d['project_id'])['total']==len(d['blocks'])



@pytest.mark.parametrize('short,pads',[('6f4016',4),('b078c7',4),('d4e9a3',2)])
def test_implicit_power_requires_named_copper(short,pads):
    from boards.functional_blocks.catalogue.audit.working import eagle
    from boards.functional_blocks.catalogue.implicit.working import expand
    ev=load(D/'analysis'/(short+'.json'))['evidence']
    r=next(r for r in inventory()[0] if r['short']==short)
    folder=ROOT/'config/part_details'/r['project_id']/'original'
    board,sch=eagle(folder,ev['eagle_aliases'])
    items=expand(folder,short,board,deepcopy(sch))
    assert len(items)==pads and all(x['direction']=='pwr' for x in items)
    p=items[0]
    board[p['net']].remove((p['ref'],p['pad']))
    with pytest.raises(ValueError):
        expand(folder,short,board,sch)


def test_checked_index_cache_is_content_addressed(tmp_path):
    from boards.functional_blocks.catalogue.ledger.working import _indexed_file
    test=tmp_path/'test.json'
    old=put(test,[1])
    assert _indexed_file(test,old)==[1]
    new=put(test,[2])
    assert _indexed_file(test,new)==[2]
    with pytest.raises(ValueError):
        _indexed_file(test,'tamper')


def test_known_canonical_paths():
    d=load(D/'analysis/ede1f3.json')
    assert d['pattern_path'][1:3]==['analog_converter','i2c']
    assert any(b['category_path']=='communication/i2c/multiplexer'
               for b in load(D/'analysis/ce29e4.json')['blocks'])



def test_no_ambiguous_legacy_hierarchy():
    from boards.functional_blocks.catalogue.catalog.working import validate_paths
    expected=validate_paths(load(D/'search.json'))
    assert expected['functional_block_communication_usb_filter']==['functional_block','communication','usb_filter']
    with pytest.raises(ValueError,match='ambiguous taxonomy'):
        validate_paths([dict(board='example',taxonomy=['functional_block','communication','usb','filter'],pattern_path=[])])


def test_gate_package_matches():
    part='electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138'
    for footprint,n,quarantine in [('SC70',3,True),('SOT-363',6,True),('SOT23-WIDE',3,False)]:
        assert bool(match_warning({'short':'example'},'Q1',dict(footprint=footprint,oomp_id=part),[{}]*n))==quarantine


def test_overlay_and_direction_labels():
    import pymupdf
    rows=inventory()[0]
    for short in ('2f6968','8bb00f','173bc5'):
        row=next(r for r in rows if r['short']==short)
        with pymupdf.open(base(row)/'presentation/functional_blocks.pdf') as pdf:
            for page in list(pdf)[:2]:
                content=page.get_text()
                names=['NEO-M8P','Spectral Triad','Converted sheet differs.'] if short=='2f6968' else ['EXTERNAL_SERIAL1_RXI','EXTERNAL_SERIAL1_TXO']
                assert all(name in content for name in names)



def test_power_controls_and_unassigned_copper():
    from boards.functional_blocks.catalogue.rails.working import trace,markdown
    f=trace(load(D/'analysis/2ba6f5.json'))
    assert {'VIN','FB','GND','SW','EN','VCC'}<=f['named'].keys()
    assert 'feedback' in f['named']['FB']['tags']
    assert 'switch_node' in f['named']['SW']['tags']
    assert all(p['leaf'] for p in f['named']['VCC']['pins'])
    charge=trace(load(D/'analysis/5586cc.json'))
    assert any(any(p['name']=='PROG' for p in item['pins']) for item in charge['named'].values())
    assert 'Whole net' in markdown(charge)
    proto=trace(load(D/'analysis/95be97.json'))
    assert {f'PR{i}' for i in range(1,24)}<=proto['copper_without_contacts'].keys()
    assert 'PR1' not in proto['named']


def test_copper_evidence_does_not_create_legacy_terminals():
    from boards.functional_blocks.catalogue.rails.working import trace
    for short in ('80114c','6d3a76','52f4eb'):
        original=load(D/'analysis'/(short+'.json'))
        old=deepcopy(original)
        report=trace(original)
        assert original==old
        if short=='52f4eb':
            assert not report['named']



def test_search_status_and_empty_records():
    from mcp_server.functions.search_functional_blocks.working import working as search
    assert search(board='52f4eb')['board_review']['status']=='non-electrical'
    assert search(board='df9be8')['board_review']['status']=='partial'
    assert search(board='52f4eb')['total']==search(board='df9be8')['total']==0
    assert search(board='0c4fe4')['board_review']['status']=='pilot'
    assert search(board='abac98',status='partial')['total']==0
    assert search(board='abac98',status='complete')['total']==5
    assert {v['catalogue_status'] for v in search(status='complete')['items']}=={'complete'}



def test_fused_outputs_and_polarity():
    from boards.functional_blocks.catalogue.rails.working import trace,label
    signals=trace(load(D/'analysis/8a645f.json'))['named']
    assert {'-12V','-12V_P','12V_P','3.3V_P','5V_P'}<=signals.keys()
    assert signals['-12V']['pins']!=signals['-12V_P']['pins']
    assert label('VIN2')=='supply' and label('FBP')=='feedback'
    assert label('PWRKEY_5V') is None
    cell=trace(load(D/'analysis/301799.json'))
    assert set(cell['named'])=={'+','-'}
    assert all(item['tags']==['polarity'] for item in cell['named'].values())



def test_header_role_inference_and_reviewer_overrides():
    from boards.functional_blocks.catalogue.headers.working import describe
    def header(short,ref):
        doc=load(D/'analysis'/(short+'.json'))
        return next(h for h in describe(doc) if h['ref']==ref)
    assert set(header('abac98','JP2')['types'])=={'i2c','spi'}
    assert 'uart' in header('597d60','JP1')['types']
    assert 'analog' in header('13a568','JP7')['types']
    assert 'motor' in header('69ca77','JP1')['types']
    assert 'Verify' in header('06100a','JP1')['description']
    assert header('006fa0','JP1')['types']==['supply_control']
    assert header('f65a9d','JP32')['types']==['prototype_strip']
    assert header('64fa9f','JP2')['types']==['fanout']


def test_header_not_supporting_component():
    from boards.functional_blocks.catalogue.headers.working import describe
    row=next(r for r in inventory()[1] if r['short']=='6afc22')
    items=describe(read(base(row)/'analysis/functional_blocks.yaml'))
    refs={x['ref'] for x in items}
    assert 'JP2' in refs and not refs.intersection({'R1','D2'})


def test_header_protocol_evidence():
    from boards.functional_blocks.catalogue.headers.working import purposes
    for pins in [{'TXD'},{'TXLED','RXLED'},{'SCL'},{'SDA'}]:
        assert not set(purposes(pins,set(),[],False,''))&{'i2c','uart'}



def test_header_search_preserves_multi_bus_evidence():
    from mcp_server.functions.search_functional_blocks.working import working
    for bus in ['I2C','spi']:
        hits=working(board='abac98',header_type=bus)['items']
        match=next(b for b in hits if any(h['ref']=='JP2' for h in b['headers']))
        assert match['header_evidence'].endswith('/analysis/header_functions.yaml')
        assert working(board=match['project'],header_type=bus,part=match['part'])['total']>0
    assert not working(board='abac98',header_type='uart')['items']


def test_special_header_purposes():
    from boards.functional_blocks.catalogue.headers.working import describe
    def roles(k):
        return {h['ref']:h for h in describe(load(D/'analysis'/(k+'.json')))}
    assert roles('9dd640')['JP3']['types']==['led_data','power']
    assert 'C5' in roles('b41db7')['J2']['description']
    assert roles('80430a')['JP2']['types']==['analog']
    assert 'Optional' in roles('df672c')['J1']['description']
    assert 'K5' not in roles('177d20')



def test_capacitor_units_need_exact_matched_identity():
    from boards.functional_blocks.catalogue.derive.working import equivalent_value
    left=dict(value='0.1uF',oomp_id='electronic_capacitor_0603_100_nano_farad')
    right=dict(left,value='100n')
    assert equivalent_value(left,right)
    assert not equivalent_value(left,dict(right,oomp_id=None))
    assert not equivalent_value(left,dict(right,value='100p'))
    assert not equivalent_value(dict(left,oomp_id=None),dict(right,oomp_id=None))


def test_header_fragment_formats():
    from boards.functional_blocks.catalogue.headers.index.working import fragment
    assert fragment('0c4fe4','B4',True)=='0c4fe4/B4'
    assert fragment('abac98','B1')=='B1'



def test_pyruler_package_examples_do_not_invent_contacts():
    from boards.functional_blocks.catalogue.partition.working import partition
    from boards.functional_blocks.catalogue.intake.working import inspect
    from boards.functional_blocks.catalogue.ledger.working import HERE
    row=next(r for r in inventory()[0] if r['short']=='4ccab6')
    doc=partition(row,inspect(row),read(HERE/'decisions.yaml').get('4ccab6',{}))
    samples=doc['evidence']['package_samples']
    assert len(samples)==33 and not set(samples).intersection(doc['components'])
    assert doc['terminal_count']==109 and not doc['issues']
    assert sum(len(x['pads']) for x in samples.values())==155
    assert all(not pad['net'] for x in samples.values() for pad in x['pads'])
    assert sum(r in samples for r,num,net in doc['routing']['pcb_only'])==155



def test_sensor_header_routes_and_filter_branches():
    from boards.functional_blocks.catalogue.headers.working import describe
    from boards.functional_blocks.catalogue.signals.working import direct
    for k,ref,order in [('ff6864','JP2','654'),('cfe2b9','SL1','432'),('345eb1','JP2','765'),('3c068a','JP1','345')]:
        doc=load(D/'analysis'/(k+'.json'))
        doc['header_functions']=describe(doc)
        axes={x['axis']:x for x in direct(doc) if x['axis']}
        assert set(axes)==set('XYZ')
        for axis,num in zip('XYZ',order):
            x=axes[axis]
            assert x['ref']==ref and x['pin']==num and x['segments_mm']>0
            assert x['branches'][0]['to']=='GND'
            assert x['peers'][0]['name']==axis+'OUT'


def test_load_cell_clock_data_does_not_imply_spi():
    from boards.functional_blocks.catalogue.headers.working import describe
    labels={x['ref']:x['types'] for x in describe(load(D/'analysis/6af9ea.json'))}
    assert 'differential' in labels['K1'] and 'differential' in labels['K2']
    assert labels['K3']==['clock_data']



def test_pdf_polarity_and_standoff_exclusion():
    from boards.functional_blocks.catalogue.drawing.working import printable
    from boards.functional_blocks.catalogue.headers.working import describe
    assert printable('T\u2212, IP\u2212, 2\u20134, \u03bcF, k\u03a9')=='T-, IP-, 2-4, \xb5F, kOhm'
    contacts={h['ref']:h for h in describe(load(D/'analysis/e9043f.json'))}
    assert contacts['J3']['types']==['current']
    assert not {'J1','J2'}.intersection(contacts)


def test_related_pir_mounts_keep_their_reference():
    from boards.functional_blocks.catalogue.partition.working import partition
    from boards.functional_blocks.catalogue.intake.working import inspect
    from boards.functional_blocks.catalogue.ledger.working import HERE
    rows={r['short']:r for r in inventory()[0]}
    for k,ref in [('69b36d','K2'),('177d20','K5'),('c34e50','K5')]:
        row=rows[k]
        d=partition(row,inspect(row),read(HERE/'decisions.yaml').get(k,{}))
        assert ref not in d['components'] and d['evidence']['mechanical_bom'][ref]['value']=='PIR_lens'



def test_exact_design_reuse_is_independent_of_editorial_note():
    from boards.functional_blocks.catalogue.registry.working import identical_reference
    for k,template in [('ff6864','43ba0d'),('3e5315','8a0ace'),('dcf927','8a0ace')]:
        doc=load(D/'analysis'/(k+'.json'))
        doc['observations']='Some other note'
        assert identical_reference(doc)==template
        next(iter(doc['components'].values()))['pins'][0]['name']='different'
        assert identical_reference(doc) is None
    doc=load(D/'analysis/cfe2b9.json')
    doc['observations']='Complete role values and named terminal bindings agree'
    assert identical_reference(doc) is None



def test_pixel_sequence_uses_electrical_connections():
    from boards.functional_blocks.catalogue.pixel_chain.working import trace
    doc=load(D/'analysis/67295b.json')
    example,=trace(doc)
    assert [p['ref'] for p in example['pixels']]==['LED'+str(i) for i in range(1,16,2)]
    assert example['before'][0]['beyond']==[['SENSE2','3']]
    led3=doc['components']['LED3']
    next(p for p in led3['pins'] if p['name']=='DI')['net']='unconnected-(LED3-DI)'
    separate=trace(doc)
    assert len(separate)==2 and sum(len(p['pixels']) for p in separate)==8
    for k,n in [('4f1814',25),('c318ea',24),('45da63',15)]:
        rows,=trace(load(D/'analysis'/(k+'.json')))
        assert len(rows['pixels'])==n



def test_display_power_alias_is_tied_to_original_symbols():
    from boards.functional_blocks.catalogue.audit.working import eagle
    from boards.functional_blocks.catalogue.implicit.working import expand
    from boards.functional_blocks.catalogue.ledger.working import ROOT
    row=next(r for r in inventory()[0] if r['short']=='42048c')
    path=ROOT/'config/part_details'/row['project_id']/'original'
    pcb,sch=eagle(path,{})
    result=expand(path,'42048c',pcb,sch)
    assert {(a['ref'],a['pin'],a['net']) for a in result}=={
        (r,name,net) for r in ('IC2','IC3') for name,net in [('VCC','+3V'),('GND','GND')]}
    pcb,sch=eagle(path,{})
    pcb['+3V'].remove(('IC3','20'))
    import pytest
    with pytest.raises(ValueError,match='power contact conflict'):
        expand(path,'42048c',pcb,sch)



def test_long_local_filename_and_exported_evidence():
    from boards.functional_blocks.catalogue.ledger.working import local_view
    row=next(r for r in inventory()[0] if r['short']=='758303')
    directory=base(row)/'presentation'
    short=directory/local_view(row['short'])
    canonical=directory/'functional_blocks.html'
    assert len(short.name)<len(canonical.name) and short.read_bytes()==canonical.read_bytes()
    assert 'presentation/blocks.html' in (base(row).parent/'README.md').read_text(encoding='utf8')
    assert local_view('abac98')=='functional_blocks.html'


def test_frozen_resume_checks_approved_identity_and_review(monkeypatch):
    import pytest
    from boards.functional_blocks.catalogue.restart.closed import working as resume
    data=dict(project_id="board",short="abcdef",stage="reviewed",status="partial",
              review=dict(machine="m",electrical="e",visual="v",audit="a"))
    monkeypatch.setattr(resume,"current",lambda row:data)
    def confirm(row,electrical,visual):
        return data,"partial",dict(data['review'],**electrical)
    resume.verify(data,confirm,{},None)
    for key in data['review']:
        with pytest.raises(ValueError,match="changed receipt"):
            resume.verify(data,confirm,{key:"different"},None)
    with pytest.raises(ValueError,match="identity drift"):
        resume.verify(dict(data,short="other"),confirm,{},None)
    data["lease"]=1
    with pytest.raises(ValueError,match="unfinished review"):
        resume.verify(data,confirm,{},None)


def test_numbered_mounts_labels_and_prototype_pads_need_source_evidence():
    import pytest
    from boards.functional_blocks.catalogue.intake.working import inspect,collect
    from boards.functional_blocks.catalogue.pinless.working import inspect as inspect_pinless
    for row in inventory()[0]:
        k=row["short"]
        if k not in ("414fb5","8fa5ef","02bdc7","5aad05","892714","fd2db5"):
            continue
        evidence,routing,issues=collect(row,inspect(row),{},{})
        _,_,_,pads,parts,_,meta=evidence
        samples=meta.get("package_samples") or meta.get("mechanical_bom")
        assert len(samples)==(20 if k=="fd2db5" else 1)
        assert not samples.keys()&parts.keys()
        r=next(iter(samples))
        assert len(pads[r])==({"414fb5":2,"fd2db5":3}.get(k,1))
        pads[r][0]["net"]="GND"
        with pytest.raises(ValueError,match="pinless footprint|prototype pad"):
            inspect_pinless(row,meta['bom'],pads,parts)


def test_single_power_name_does_not_admit_other_pins():
    from boards.functional_blocks.catalogue.audit.working import eagle
    from boards.functional_blocks.catalogue.implicit.working import expand
    from boards.functional_blocks.catalogue.ledger.working import ROOT
    row=next(r for r in inventory()[0] if r['short']=='f5aa88')
    folder=ROOT/'config/part_details'/row['project_id']/'original'
    pcb,sch=eagle(folder,{})
    proof=expand(folder,'f5aa88',pcb,sch)
    assert [(p['ref'],p['pad'],p['net']) for p in proof]==[('IC1','2','VCC')]


def test_dry_run_reports_unknown_children_and_path_collisions():
    import pytest
    from boards.functional_blocks.catalogue.preflight.working import inspect_roles,check_path
    b=dict(category_path='connector/header',primary='J1',nested=[dict(module='unresolved_part',refs=['U3'])])
    assert inspect_roles(dict(blocks=[b]))==['unresolved child U3']
    b['nested'][0]['module']='connector_usb'
    assert not inspect_roles(dict(blocks=[b]))
    paths={}
    check_path(paths,['board_pattern','analog_switch'])
    with pytest.raises(ValueError,match='use existing path'):
        check_path(paths,['board_pattern','analog','switch'])


def test_shared_contacts_across_reserved_design_names():
    from boards.functional_blocks.catalogue.comparisons.working import collect,comparisons,contribution
    from collections import defaultdict
    import copy
    rows={r['short']:r for r in inventory()[0]}
    matches=defaultdict(list)
    for k in ('4bd1af','84738c','0eba21','97558d'):
        data=load(base(rows[k])/'analysis/functional_blocks.yaml')
        collect(data,'complete',data['owner'],matches)
    out=list(comparisons(matches))
    assert len(out)==8 and all(x['public_ids']==2 for x in out)
    data=copy.deepcopy(data)
    b=data['blocks'][0]
    initial=contribution(data,b)
    data['components'][b['primary']]['pins'][0]['net']='CHANGED'
    assert initial!=contribution(data,b)
    held=defaultdict(list)
    collect(data,'partial',data['owner'],held)
    assert not held


def test_check_named_host_connections_and_card_edges():
    from boards.functional_blocks.catalogue.headers.working import physical
    def accepts(path,fp,r="U1"):
        return physical(dict(category_path=path,primary=r),dict(footprint=fp,value="",pads=[]),r,True)
    assert accepts("connector/feather","FEATHERWING","MS1")
    assert accepts("connector/host/raspberry_pi","RASPBERRYPI_40PIN","RPI1")
    assert accepts("programming/debug_port","2X03","J3")
    assert not accepts("connector/host/microbit","MICRO_BIT-RA_SMD")
    assert not accepts("connector/micromod","M.2-CONNECTOR-E")


def test_specific_component_conflicts():
    from boards.functional_blocks.catalogue.component_check.working import review_match
    diode='electronic_diode_schottky_sod_323_bat54w'
    assert review_match('BAT60A',diode) and review_match('PMEG4005EJ',diode)
    assert not review_match('BAT54W',diode)
    bead='electronic_ferrite_bead_0603_600_ohm_500_milliamp'
    assert review_match('Ferrite',bead)
    assert not review_match('600 ohm 500mA',bead)


def test_legacy_wire_reconstruction_requires_junction_and_label_position():
    import pytest
    from boards.functional_blocks.catalogue.recovery.placed.working import groups
    pins={str(i):('p','input',point) for i,point in enumerate(((0,5),(10,5),(5,0),(5,10)))}
    parts={'U1':{'pins':pins}}
    wire='Wire Wire Line\n 0 5 10 5\nWire Wire Line\n 5 0 5 10\n'
    assert len(groups(wire,parts)[0])==2
    assert len(groups(wire+'Connection ~ 5 5\n',parts)[0])==1
    assert len(groups(wire+'Text Label 3 5 0 40 ~ 0\nD\n',parts)[0])==2
    with pytest.raises(ValueError,match='ambiguous label'):
        groups(wire+'Text Label 5 5 0 40 ~ 0\nD\n',parts)


def test_reconstructed_sheet_and_physical_jtag_sites():
    from boards.functional_blocks.catalogue.recovery.placed.working import probe
    from boards.functional_blocks.catalogue.ledger.working import D,load
    assert probe('fd6705')['proof']['terminals']==36
    data=load(D/'analysis/bd9b26.json')
    assert len(data['evidence']['alternative_footprints']['sites'])==4
    assert len(data['components']['J2']['pins'])==5 and len(data['components']['J2']['pads'])==20
    assert not data['components']['J1']['oomp_id'] and data['components']['J1']['candidate_id']
    assert not data['issues'] and data['terminal_count']==53


def test_multi_page_comparison_keeps_repeated_placements_and_sheet_numbers():
    import pytest
    from boards.functional_blocks.catalogue.verify.sheets.working import targets
    record=dict(evidence=dict(sheets=[{'page':x} for x in (1,2,3)]),
        components={'J1':dict(placements=[dict(page=2,at_mm=[23,12])]),
                    'U1':dict(placements=[dict(page=2,at_mm=[12,12]),dict(page=3,at_mm=[12,12])])},
        blocks=[dict(primary='J1',supporting=[]),dict(primary='U1',supporting=['J1'])])
    pages,seen,samples=targets(record)
    assert pages-seen=={1} and samples==[(0,{2:[[23,12]]}),(1,{2:[[12,12],[23,12]],3:[[12,12]]})]
    record['components']['U1']['placements'][1]['page']=4
    with pytest.raises(ValueError,match='unknown schematic sheet'):
        targets(record)


def test_renamed_eagle_supply_checked_at_original_gate():
    from boards.functional_blocks.catalogue.audit.working import eagle
    from boards.functional_blocks.catalogue.implicit.working import expand
    from boards.functional_blocks.catalogue.ledger.working import ROOT
    row=next(r for r in inventory()[0] if r['short']=='5e9daf')
    folder=ROOT/'config/part_details'/row['project_id']/'original'
    pcb,sch=eagle(folder,load(D/'analysis/5e9daf.json')['evidence']['eagle_aliases'])
    proof=expand(folder,'5e9daf',pcb,sch)
    assert {(p['ref'],p['pin']) for p in proof}=={('ARD0','3V'),('ARD0','VIN')}

def test_digital_range_header_is_not_a_diode_or_jumper():
    from boards.functional_blocks.catalogue.headers.working import physical
    b=dict(category_path='connector/header/io',primary='D0-7')
    c=dict(footprint='working-import-fps:1X08-CLEANBIG',pads=[dict(number=str(n)) for n in range(1,9)])
    assert physical(b,c,'D0-7',True)
    assert not physical(b,c,'D0-7',False)
    assert not physical(b,c,'D0-6',True)
    assert not physical(b,c,'D3_ISO0',True)
    c['pads'][-1]['number']='1'
    assert not physical(b,c,'D0-7',True)

def test_audio_test_rows_need_original_header_pads():
    from boards.functional_blocks.catalogue.headers.working import physical
    d=load(D/'analysis/f1cf7e.json')
    for r in ('TP1','TP2','TP3'):
        c=deepcopy(d['components'][r])
        b=next(b for b in d['blocks'] if b['primary']==r)
        assert physical(b,c,r,True)
        assert not physical(b,c,r,False)
        c['pins'].pop()
        assert not physical(b,c,r,True)

def test_castellated_header_needs_both_contacts_on_each_signal():
    from boards.functional_blocks.catalogue.headers.working import physical
    for k in ('bb6a49','6a76ad','14743f','3a8b43'):
        d=load(D/'analysis'/f'{k}.json')
        for r in ('JP1','JP3'):
            c=deepcopy(d['components'][r])
            b=dict(category_path='connector/header',primary=r)
            assert physical(b,c,r,True)
            assert not physical(b,c,r,False)
            for item in c['pads']+c['pins']:
                if item.get('pin',item.get('number'))=='2C':
                    item['net']='SEPARATE'
            assert not physical(b,c,r,True)

def test_ferrite_impedance_does_not_establish_current():
    from boards.functional_blocks.catalogue.component_check.working import review_match
    part='electronic_ferrite_bead_0603_600_ohm_500_milliamp'
    for label in ('30\u03a9/1.8A','470 Ohm','FERITE 2.5K','600Ohm/100MHz','ferrite'):
        assert review_match(label,part)
    assert not review_match('600 ohm 500mA',part)
    assert not review_match('FB, 2A','electronic_ferrite_bead_0805_220_ohm_2_amp_murata_blm21pg221sn1d')

def test_avr_speed_is_not_a_model_suffix():
    from boards.functional_blocks.catalogue.derive.working import classify
    for value,model in [('ATTINY85-20S','attiny85'),('ATMEGA48-10PI','atmega48'),('ATMEGA4810','atmega4810')]:
        assert classify('IC1',dict(value=value,symbol='ATMEGAPI',pins=[{}]*28,footprint='DIL28-3'),
                        'controller/microcontroller')=='controller/microcontroller/'+model

def test_review_group_requires_more_than_one_reference():
    from boards.functional_blocks.catalogue.preflight.working import check_groups
    for members in (['J2'],['J2','J2'],'J2 J3'):
        with pytest.raises(ValueError,match='use refs'):
            check_groups(dict(groups=[['connector/header','Upper digital',members,'Row']]))
    check_groups(dict(refs={'J2':'connector/header/thing_plus'}))
    check_groups(dict(groups=[['connector/header','Upper digital',['J2','R1'],'Pull-up on contact 2']]))

def test_dense_sheet_cautions_print_in_full():
    from boards.functional_blocks.catalogue.drawing.working import render,fitz
    for k in ('c3db2e','31474c'):
        row=next(r for r in inventory()[0] if r['short']==k)
        d=load(base(row)/'analysis/functional_blocks.yaml')
        encoded,_=render(d)
        with fitz.open(stream=encoded,filetype='pdf') as pdf:
            for page in pdf:
                assert f"See all {len(d['issues'])} diagnostics in the analysis." in page.get_text()
                assert 'Schematic and PCB disagree' in page.get_text()

def test_pdf_preserves_optical_part_suffix():
    from boards.functional_blocks.catalogue.drawing.working import render,fitz
    row=next(r for r in inventory()[0] if r['short']=='f32d71')
    data=load(base(row)/'analysis/functional_blocks.yaml')
    with fitz.open(stream=render(data)[0],filetype='pdf') as pdf:
        assert 'PHOTOTRANSISTOR_PT19-315C' in pdf[2].get_text()

def test_charlieplex_positions_are_not_capacitors():
    from boards.functional_blocks.catalogue.derive.working import classify
    for k,count in [('457be5',128),('297563',105),('f9d8db',144)]:
        data=load(D/'analysis'/f'{k}.json')
        leds=[(r,c) for r,c in data['components'].items() if r.startswith('C') and 'CHIPLED' in c['footprint']]
        assert len(leds)==count
        for ref,c in leds:
            assert classify(ref,c,'analog/capacitor')=='lighting/led'
    cap=dict(value='100n',symbol='C',footprint='C0603',pins=[dict(name='1'),dict(name='2')])
    assert classify('C2-1',cap,'analog/capacitor')=='analog/capacitor'

def test_direct_native_shield_ground_requires_exact_sites_and_wire():
    from boards.functional_blocks.catalogue.recovery.shield.working import CASES,verify,direct
    from kicad_agents import sexpr as sx
    for row in inventory()[0]:
        if row['short'] not in CASES:
            continue
        d=load(D/'analysis'/(row['short']+'.json'))
        raw=load(base(row)/'mcp_assets/schematic/netlist.json')['symbols']
        pads={r:c['pads'] for r,c in d['components'].items()}
        proof=verify(row,raw,pads)
        assert len(proof['changes'])==len(CASES[row['short']])
        pads['J1']=[p for p in pads['J1'] if p['number']!='S1']
        with pytest.raises(ValueError,match='ground pads'):
            verify(row,raw,pads)
        sheet=sx.load(ROOT/'config/part_details'/row['project_id']/'original/working.kicad_sch')
        point=proof['changes'][0]['ground_mm']
        ground=next(s for s in sx.children(sheet,'symbol') if list(map(float,sx.child(s,'at')[1:3]))==point)
        sx.child(ground,'lib_id')[1]='power:VCC'
        with pytest.raises(ValueError,match='ground mismatch'):
            direct(sheet,'J1')


def test_units_follow_pads_and_page_instead_of_xml_order():
    from boards.functional_blocks.catalogue.recovery.units.working import match,CASES,recover
    pairs={(3,'B'):{'5','4','2'},(4,'A'):{'7','6','1'}}
    assert match({'7','6','1'},pairs,4)==(4,'A')
    for pins,n in (({'7','6','1'},3),({'7','6'},4),(set(),4)):
        with pytest.raises(ValueError,match='gate'):
            match(pins,pairs,n)
    counts={}
    for row in inventory()[0]:
        if row['short'] not in CASES:
            continue
        report=load(base(row)/'mcp_assets/schematic/netlist.json')
        old=sum(len(s['placements']) for s in report['symbols'])
        symbols,proof=recover(row,report)
        counts[row['short']]=len(proof['changes'])
        assert sum(len(s['placements']) for s in report['symbols'])==old
        assert sum(len(s['placements']) for s in symbols)==old+len(proof['changes'])
        assert all(len(s['pages'])>1 for s in symbols if s['reference'] in CASES[row['short']])
    assert counts=={'16958c':1,'6efdcc':2,'c6430b':5,'1ea811':2,'c32ede':3,'c8cbe4':1,'f478e0':3}



def test_mixed_spi_i2c_header_on_qwiic_block_needs_all_pairs():
    from boards.functional_blocks.catalogue.headers.working import describe,physical
    for row in inventory()[0]:
        if row['short'] not in ('9ea8de','4be990','f8ee81'):
            continue
        d=load(base(row)/'analysis/functional_blocks.yaml')
        item,=[x for x in describe(d) if x['ref']=='JP2']
        assert {'i2c','spi','analog','gpio'}==set(item['types'])
        assert len(item['assignments'])==20
        b=next(b for b in d['blocks'] if b['id']==item['block'])
        c=d['components']['JP2']
        assert physical(b,c,'JP2',True)
        for group,number in (('pads','number'),('pins','pin')):
            wrong=[dict(p,net='X') if p[number]=='1B' else p for p in c[group]]
            assert not physical(b,{**c,group:wrong},'JP2',True)
            assert not physical(b,{**c,group:wrong[:-1]},'JP2',True)



def test_open_combo_position_and_open_isp_supply_stay_unassigned():
    from boards.functional_blocks.catalogue.headers.working import describe,physical
    for row in inventory()[0]:
        if row['short'] not in ('f86e88','c3475d','f05299'):
            continue
        d=load(base(row)/'analysis/functional_blocks.yaml')
        combo=row['short']=='f86e88'
        ref='JP2' if combo else 'JP1'
        item,=[x for x in describe(d) if x['ref']==ref]
        assert set(item['types'])==({'i2c','spi','gpio'} if combo else {'isp','spi'})
        assert len(item['assignments'])==(20 if combo else 6)
        c=d['components'][ref]
        b=next(b for b in d['blocks'] if b['id']==item['block'])
        for p in c['pads']:
            if p['number']==('3B' if combo else '2'):
                p['net']='VCC'
        assert not physical(b,c,ref,True)


def test_schematic_comparison_includes_recovered_block_even_on_seen_sheet():
    from boards.functional_blocks.catalogue.verify.sheets.working import targets
    d=dict(evidence=dict(sheets=[{'page':1},{'page':2}],
                         recovered_placements=dict(changes=[dict(placement=dict(reference='R14'))])),
           components={r:dict(placements=[dict(page=n,at_mm=[2,4])for n in (1,2)])for r in ['A','B','R14']},
           blocks=[dict(primary=r,supporting=[])for r in ['A','B','R14']])
    assert [i for i,_ in targets(d)[2]]==[0,2]
    d['blocks'].pop()
    with pytest.raises(ValueError,match='recovered locations'):
        targets(d)



def test_native_ten_land_combined_header_matches_single_numbered_row():
    from boards.functional_blocks.catalogue.headers.working import physical
    b={'category_path':'connector/i2c/qwiic','primary':'J13'}
    nets=['/IO5_SCL','/IO4_SDA','3.3V','GND','/IO22_SCK','/IO20_POCI','/IO23_PICO','/IO21_~{CS}','/IO35','/IO34']
    c=dict(footprint='SparkFun-Connector:1x10_SMD_Combined',pins=[dict(pin=str(i),net=n) for i,n in enumerate(nets,1)],
           pads=[dict(number=str(i),net=n) for i,n in enumerate(nets,1)])
    assert physical(b,c,'J8',True)
    c['pads'][0]['net']=nets[1]
    assert not physical(b,c,'J8',True)
    c['pads'][0]['net']=nets[0]
    c['pins'][0]['pin']=c['pads'][0]['number']='0'
    assert not physical(b,c,'J8',True)



def test_closed_resume_parallel_reader_keeps_open_waves_and_errors(monkeypatch):
    from boards.functional_blocks.catalogue.restart.closed import working as resume
    rows=[dict(short=str(i),wave='L' if i%3 else 'M') for i in range(12)]
    visited=[]
    def probe(row,*args):
        visited.append(row['short'])
        if row['short'] in ('2','10'):
            raise ValueError('changed '+row['short'])
    monkeypatch.setattr(resume,'verify',probe)
    pending,errors=resume.verify_all(rows,{'L'},None,{},None)
    assert pending==rows[::3]
    assert sorted(visited)==sorted(str(i) for i in range(12) if i%3)
    assert list(errors.items())==[('2','changed 2'),('10','changed 10')]


def test_snapshot_checks_bytes_and_time(tmp_path,monkeypatch):
    from boards.functional_blocks.catalogue.restart import working as runner
    monkeypatch.setattr(runner,'ROOT',tmp_path)
    records=[tmp_path/f'{i}.txt' for i in range(32)]
    for i,p in enumerate(records):
        p.write_text(str(i))
    before=runner.snapshot(records)
    assert before=={p.name:(runner.digest(p),p.stat().st_mtime_ns) for p in records}
    records[15].write_text('edited')
    after=runner.snapshot(records)
    assert [name for name in before if before[name]!=after[name]]==['15.txt']



def test_manufacturer_comparison_keeps_independent_contact_evidence():
    from boards.functional_blocks.catalogue.reconcile.vendors.working import manufacturer
    assert manufacturer('sparkfun')==manufacturer('sparkfun_x')
    assert manufacturer('sparkfun')!=manufacturer('adafruit')
    assert manufacturer('soldered_electronics')=='soldered_electronics'

