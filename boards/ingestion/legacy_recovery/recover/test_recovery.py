"""Recovery invariants, using synthetic net membership and text fixtures only."""
import pytest
from boards.ingestion.legacy_recovery.recover.check import compare
from boards.ingestion.legacy_recovery.recover.compat import sheet_copy
from boards.ingestion.legacy_recovery.recover.select import flat
from boards.ingestion.legacy_recovery.recover.review import only_marks
from boards.ingestion.legacy_recovery.recover import select

PCB=b'''(kicad_pcb
(module M (fp_text reference A) (pad "1" smd rect (net 1 BUS)) (pad 2 smd rect))
(footprint M (property "Reference" B) (pad 1 smd rect (net 1 BUS)) (pad 2 smd rect)))'''
XML='''<export><components>
<comp ref="A"><libsource part="P"/></comp><comp ref="B"><libsource part="P"/></comp>
</components><libparts><libpart part="P"><pins><pin num="1"/><pin num="2"/></pins></libpart></libparts>
<nets><net name="other"><node ref="A" pin="1"/><node ref="B" pin="1"/></net></nets></export>'''


def check(tmp_path,board=PCB,xml=XML):
    net=tmp_path/'nets.xml'
    net.write_text(xml)
    return compare(board,net,{'A','B','#PWR01'})


def test_net_identity(tmp_path):
    assert check(tmp_path)['status']=='pin_match'
    mismatch=XML.replace('ref="B" pin="1"','ref="B" pin="2"')
    assert check(tmp_path,xml=mismatch)['status']=='connectivity_conflict'


def test_qualified_def_preserves_pin_and_field(monkeypatch):
    raw=['DEF ~Example:Name U', 'F1 "Example:Name"', 'ALIAS Example:Other', 'X Label 1 0 0', 'ENDDEF']
    monkeypatch.setattr(select,'blocks',lambda *args:{'id':raw})
    row=dict(kind='legacy',path='unused',sha256='unused',digest='id',
             identifier='Example:Other',requested='Example:Other')
    label,contents=select.preserved_legacy(row)
    assert label=='Example_Name'
    assert contents.splitlines()==['DEF ~Example_Name U',raw[1],'ALIAS Example_Other',*raw[3:]]
    with pytest.raises(ValueError,match='nickname mismatch'):
        select.preserved_legacy(dict(row,requested='Unknown:Other'))


def test_unconnected_pin_mismatch(tmp_path):
    assert check(tmp_path,PCB.replace(b'pad 2',b'pad 3',1))['status']=='net_match_review'


def test_repeated_unconnected_marks(tmp_path):
    extra=b'(module MARK (fp_text reference Fiducial_Mark) (pad "1" smd rect))'
    r=check(tmp_path,PCB[:-1]+extra+extra+b')')
    assert r['status']=='net_match_review' and len(r['unconnected_board_only'])==2
    assert not only_marks(r)
    mark=extra.replace(b'module MARK',b'module Vendor:Fiducial_Mark')
    proof=check(tmp_path,PCB[:-1]+mark+mark+b')')
    assert only_marks(proof) and proof['status']=='net_match_review'
    assert not only_marks(check(tmp_path,PCB[:-1]+mark.replace(b'"1"',b'"2"')+b')'))
    assert not only_marks(check(tmp_path,PCB[:-1].replace(b'pad 2',b'pad 3',1)+mark+b')'))
    live=extra.replace(b'rect)',b'rect (net 1 BUS))')
    assert check(tmp_path,PCB[:-1]+live+b')')['status']=='connectivity_conflict'
    with pytest.raises(ValueError,match='duplicate'):check(tmp_path,PCB[:-1]+live+live+b')')


def test_actual_unnumbered_reference(tmp_path):
    listing=XML.replace('</components>','<comp ref="LOGO1"><libsource part="Logo"/></comp></components>').replace(
        '</libparts>','<libpart part="Logo"/></libparts>')
    path=tmp_path/'out.xml'
    path.write_text(listing)
    board=PCB[:-1]+b'(module Logo (fp_text reference LOGO1)))'
    assert compare(board,path,{'A','B','LOGO1'})['status']=='pin_match'
    assert compare(PCB,path,{'A','B','LOGO1'})['status']=='net_match_review'


def test_duplicate_net(tmp_path):
    bad=XML.replace('</nets>','<net><node ref="B" pin="1"/></net></nets>')
    with pytest.raises(ValueError,match='undeclared'):check(tmp_path,xml=bad)


def test_unmodified_and_legacy_headers():
    raw=b'EESchema Schematic File Version 4\r\n$Descr A4 1 2\r\n'
    assert sheet_copy(raw)==(raw,[])
    raw=b'EESchema Schematic File Version 2  date 1/1/2014\n$Descr A 11000 8500\n'
    assert sheet_copy(raw)[0]==b'EESchema Schematic File Version 2\n$Descr User 11000 8500\n'
    assert flat('Library:Part')=='Library_Part'


def test_alias_requires_root_and_field_agreement():
    raw=b'''EESchema Schematic File Version 4
$Comp
L power:GND #PWR05009
U 1 1 AB123
P 10 10
AR Path="/XY/AB123" Ref="#PWR05009" Part="1"
AR Path="/AB123" Ref="#PWR0109" Part="1"
F 0 "#PWR0109" H 10 10 50 0000 C CNN
$EndComp
'''
    assert b'L power:GND #PWR0109' in sheet_copy(raw)[0]
    changed=raw.replace(b'F 0 "#PWR0109"',b'F 0 "#PWR05009"')
    assert sheet_copy(changed)==(changed,[])
