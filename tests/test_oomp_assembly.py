from pathlib import Path
import hashlib
import pytest
from kicad_agents import kicad_sexpr as sx
from kicad_agents.oomp_assembly import prepare_board, registration
from kicad_agents.work_queue import save_json

PADS = '(pad "1" smd rect (at 0 0)) (pad "2" smd rect (at 0 2))'


@pytest.mark.parametrize(('side', 'pad_y'), [('F.Cu', 2), ('B.Cu', -2)])
def test_registration_on_both_sides(side, pad_y):
    master = sx.parse(f'(footprint "master" {PADS})')
    placed = sx.parse(f'(footprint "placed" (layer "{side}") (pad "1" smd rect (at 2 1))'
                      f'(pad "2" smd rect (at 2 {1+pad_y})))')
    assert registration(master, placed) == pytest.approx((2+1j, 0, 0))
    placed[-1][1] = 'unknown'
    with pytest.raises(ValueError, match='pad sets'):
        registration(master, placed)


def test_assembly_uses_matched_oomp_only_and_preserves_source(tmp_path):
    parts = tmp_path/'electronics/parts'
    part = parts/'chip'
    footprint = part/'data/kicad/machine_solder/chip.kicad_mod'
    footprint.parent.mkdir(parents=True)
    footprint.write_text(f'(footprint "chip" {PADS})')
    model = part/'data/model_3d.step'
    model.write_bytes(b'reviewed-model')
    board = tmp_path/'workbook'
    source = board/'data/kicad_file.kicad_pcb'
    source.parent.mkdir(parents=True)
    fps = []
    components = []
    for name, accepted, status, attr in [('U1',True,'matched',''),('U2',False,'matched',''),
                                         ('U3',True,'ambiguous',''),('U4',True,'matched','(attr dnp)')]:
        fps.append(f'(footprint "local" (layer "F.Cu") (transform (translate 19 -2) (rotate 180) (scale 1 1))'
                   f'(property "Reference" "{name}") {attr} {PADS} (model "original.step"))')
        components.append({'reference':name, 'pcb':{'value':'chip'},
                           'oomp':{'status':status,'accepted':accepted,'oomp_id':'chip'}})
    source.write_text('(kicad_pcb '+' '.join(fps)+')')
    before = source.read_bytes()
    save_json(board/'data/generated_data/project.json', {'components':components})
    save_json(board/'data/blender/model_bindings.json', {'chip':{'path':model.relative_to(parts.parent).as_posix(),
              'sha256':hashlib.sha256(model.read_bytes()).hexdigest()}})
    output = tmp_path/'assembly.kicad_pcb'
    result = prepare_board(board, parts, output)
    assert result['counts']['placed'] == 1
    assert result['counts']['excluded'] == 1 and result['counts']['unmatched'] == 2
    assert source.read_bytes() == before and 'original.step' not in output.read_text()
    assert not list(board.rglob('*.step'))
    root = sx.parse(output.read_text())
    carrier = sx.children(root,'footprint')[-1]
    assert list(map(float,sx.child(carrier,'at')[1:])) == pytest.approx([19,-2,180])
    assert sx.children(carrier,'model')[0][1] == model.as_posix()
    model.write_bytes(b'changed')
    assert prepare_board(board, parts, output)['counts']['placed'] == 0
