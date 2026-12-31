from xml.etree import ElementTree as ET

import pytest

from boards.ingestion.processing.repairs import paper, perimeter, references, syntax, single, parser_upgrade
from boards.ingestion.processing.repairs import ground, symbols
from kicad_agents import kicad_sexpr as sx, sexpr


@pytest.mark.parametrize(('source','width','height'), [
    ('$Descr A 11000 8500',11000,8500),
    ('$Descr B 17000 11000',17000,11000),
    ('$Descr B 11000 17000 portrait',11000,17000),
    ('$Descr USLedger 17000 11000',17000,11000),
    ('$Descr A3 11693 16535 portrait',11693,16535),
    ('$Descr C 22000 17000',22000,17000),
])
def test_layout(source, width, height):
    assert paper.layout((source+'\r\n').encode()) == (source,width,height)


@pytest.mark.parametrize('raw', [b'$Descr B 11000 17000', b'$Descr A 0 0',
                                b'$Descr A4 11693 8268',b'$Descr User 11693 8268'])
def test_unrelated_layouts(raw):
    assert paper.layout(raw) is None


def staging(tmp_path):
    folder = tmp_path/'publish/original_converted'
    folder.mkdir(parents=True)
    return folder


def test_dimensions_checked_and_source_restored(tmp_path):
    folder = staging(tmp_path)
    sheet = folder/'working.sch'
    initial = b'$Descr B 11000 17000 portrait\r\n'
    sheet.write_bytes(initial)
    def wrong_size(folder):
        assert sheet.read_bytes() == b'$Descr User 11000 17000\r\n'
        (folder/'working.kicad_sch').write_text('(kicad_sch (paper "User" 431.8 279.4))')
        return {}
    with pytest.raises(ValueError, match='dimensions'):
        paper.upgrade(wrong_size, folder)
    assert sheet.read_bytes() == initial


SCH = '''$Comp
L Sensor:BMP280 U2
U 1 1 5DC20258
P 500 200
F 0 "U2" H 500 200
F 1 "BMP280" H 500 200
F 2 "Package_LGA:8" H 500 200
$EndComp
'''
PCB = '''(kicad_pcb
  (module Package_LGA:8 (path /5DC20258)
    (fp_text reference BMP280 (at 1 1))
    (fp_text value BMP280 (at 1 2))
    (pad 1 smd rect (net 1 GND))))'''


def test_exclusive_schematic_path():
    aliases = references.plan(SCH,PCB)
    assert len(aliases) == 1 and aliases[0]['board'] == 'BMP280'
    assert references.align(SCH,aliases) == SCH.replace('U2','BMP280')
    assert not references.plan(SCH,PCB.replace('5DC20258','5DC20259'))
    assert not references.plan(SCH,PCB.replace('Package_LGA:8','Package_LGA:12'))
    assert not references.plan(SCH,PCB.replace('value BMP280','value BME280'))
    assert not references.plan(SCH,PCB.replace('(net 1 GND)',''))
    assert not references.plan(SCH+SCH,PCB)
    assert not references.plan(SCH,PCB[:-1] + PCB[PCB.index('(module'):])
    assert not references.plan(SCH.replace('U2','U?'),PCB)


def test_restore_on_netlist_failure(tmp_path):
    folder = staging(tmp_path)
    sheet = folder/'working.sch'
    source = tmp_path/'source.kicad_pcb'
    source.write_bytes(PCB.encode())
    sheet.write_bytes(SCH.encode())
    def reject(folder,cli,source):
        assert 'U2' not in sheet.read_text()
        raise ValueError('Legacy netlist differs')
    with pytest.raises(ValueError, match='Legacy netlist differs'):
        references.upgrade(reject,folder,None,source)
    assert sheet.read_bytes() == SCH.encode()


def test_outline_scope():
    sample = b'(fp_arc (start 0 0) (end 1 1) (angle 90) (layer Edge.Cuts))'
    assert perimeter.applies(sample)
    assert not perimeter.applies(sample.replace(b'Edge.Cuts',b'Dwgs.User'))
    assert not perimeter.applies(sample+b'\n(gr_line (start 0 0) (layer Edge.Cuts))')


def test_only_structural_syntax():
    raw = (b'Rev"v1.2"\r\nComp "O"\r\n$Bitmap\r\nPos 100 200\r\nScale 1,000000\r\nData\r\n'
           b'Entry Bus Bus\r\n\t10 10 20 20\r\nScale 1,000000\r\n')
    normalized, edits = syntax.normalize(raw,b'')
    assert edits == dict(revision=1, bitmap_scale=1, bus_segments=1)
    assert normalized.endswith(b'Wire Bus Line\r\n\t10 10 20 20\r\nScale 1,000000\r\n')
    assert b'Scale 1.000000' in normalized
    assert not syntax.normalize(normalized,b'')[1]


def test_hidden_graphics_must_have_no_pins():
    data = b'$Comp\nL Logo:LOGO_O #G?\nF 0 "#G?" H 0 0\nF 2 "" H 0 0\n$EndComp\n'
    cache = b'DEF Logo_LOGO_O #G 0 40 Y Y 1 F N\nDRAW\nENDDRAW\nENDDEF\n'
    changed, edits = syntax.normalize(data,cache)
    assert edits == {'internal_references':1} and changed.count(b'#G7000000') == 2
    assert not syntax.normalize(data,cache.replace(b'ENDDRAW',b'X P 1 0 0 0 U 30 30 0 0 W N\nENDDRAW'))[1]
    assert not syntax.normalize(data,b'')[1]


def test_parenthesis_legends_are_text():
    assert sexpr.loads('(pcb (label ")") (label "("))') == ['pcb',['label',')'],['label','(']]
    with pytest.raises(sexpr.SExpressionError):
        sexpr.loads('(pcb))')


def test_parser_transition_requires_unchanged_nonparenthesis_inputs(tmp_path):
    p = parser_upgrade
    old = {p.PARSER:p.BEFORE, 'other':'v1'}
    new = {p.PARSER:p.AFTER, 'other':'v1'}
    (tmp_path/'working.kicad_pcb').write_text('(pcb (label "A"))')
    assert p.comparable('extract',old,new,tmp_path)==new
    assert p.comparable('extract',old,dict(new,other='v2'),tmp_path)!=dict(new,other='v2')
    assert p.comparable('match',old,new,tmp_path)==old
    (tmp_path/'child.kicad_sch').write_text('(label ")")')
    assert p.comparable('extract',old,new,tmp_path)==old


def test_isolated_breakout_requires_all_pads_and_all_pins():
    xml = ET.fromstring('''<export><components><comp ref="U1"/></components>
        <libparts><libpart><pins><pin num="1"/><pin num="2"/></pins></libpart></libparts>
        <nets><net name="VCC"><node ref="U1" pin="1"/></net>
        <net name="unconnected-(U1-Pad2)"><node ref="U1" pin="2"/></net></nets></export>''')
    board = '''(kicad_pcb (footprint Device (property Reference U1)
        (pad 1 smd rect (layers F.Cu) (net VCC))
        (pad 1 thru_hole rect (layers *.Cu) (net VCC))
        (pad 2 smd rect (layers F.Cu) (net "Net-(U1-Pad2)"))))'''
    assert single.validate(xml,{'U1'},sx.parse(board))['physical_pads']==3
    for problem in [board.replace('VCC','GND',1),board.replace('(pad 2','(pad 3'),
                    board.replace('(net VCC)','',1),board.replace('U1-Pad2','U1-Pad1')]:
        with pytest.raises(ValueError):
            single.validate(xml,{'U1'},sx.parse(problem))


def test_library_prefix_from_local_cache_only():
    cache = 'DEF OLIMEX_Connectors_BH10S J 0 0 Y Y 1 F N\nENDDEF\n'
    sheet = '$Comp\r\nL RT1010Py-DevKit_RevB:BH10S J1\r\n$EndComp\r\n'
    changed, mapping = symbols.resolve(sheet,cache)
    assert changed == sheet.replace('RT1010Py-DevKit_RevB:','OLIMEX_Connectors_')
    assert mapping == {'RT1010Py-DevKit_RevB:BH10S':'OLIMEX_Connectors_BH10S'}
    for other in ('',cache+cache,cache+cache.replace('Connectors','Parts'),
                  cache.replace('BH10S','BH10'),cache.replace(' J ',' #PWR ').replace(' F N',' F P')):
        with pytest.raises(ValueError):
            symbols.resolve(sheet,other)


def test_fabrication_holes_do_not_hide_pin_changes():
    xml = ET.fromstring('''<export><components><comp ref="J1"/><comp ref="J2"/></components>
        <nets><net name="GND"><node ref="J1" pin="1"/><node ref="J2" pin="2"/></net></nets></export>''')
    board = '''(kicad_pcb
        (footprint A (property Reference J1) (pad 1 smd rect (net GND)))
        (footprint B (property Reference J2) (pad 2 smd rect (net GND)))
        (footprint vna_footprints:VIA_OSH4LAYER_MIN (at 30 20) (uuid abc)
          (property Reference REF** (hide yes))
          (pad 1 thru_hole circle (size 0.381 0.381) (at 0 0) (drill 0.254)
            (layers *.Cu) (net GND))))'''
    assert ground.validate(xml,{'J1','J2'},sx.parse(board))['grounded_holes']==1
    for bad in [board.replace('0.254','0.3'),board.replace('GND','VCC'),board.replace('pad 2','pad 3'),
                board.replace('(uuid abc)','(uuid abc) (path /ABC)'),board.replace('hide yes','hide no')]:
        with pytest.raises(ValueError):
            ground.validate(xml,{'J1','J2'},sx.parse(bad))
