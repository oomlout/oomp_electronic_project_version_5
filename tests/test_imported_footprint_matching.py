import pytest

from kicad_agents import kicad_sexpr as sx
from kicad_agents.kicad_processing_agent import _parse_pcb
from kicad_agents.oomp_assembly import registration
from kicad_agents.oomp_matching_agent import OompPartIndex, match_component, parse_resistance_ohms
from kicad_agents.pad_registration import JST_SH4, JST_SH4_VERTICAL, SH4_VERTICAL_LAYOUT
from kicad_agents.production_jlc_agent import _automatic_skip_reasons, _board_flags
from project_config import COMPONENT_PARTS


@pytest.fixture(scope='module')
def index():
    return OompPartIndex(COMPONENT_PARTS)


def imported(ref, name, value, contacts, symbol=''):
    footprint = 'example-import-fps:' + name
    pads = [{'number': number, 'type': 'smd', 'local_position': {'x': x, 'y': y}}
            for number, x, y in contacts]
    unit = {'library_id': symbol, 'properties': {'Value': value, 'Footprint': footprint}}
    return {'reference': ref, 'schematic': {'units': [unit]},
            'pcb': {'library_id': footprint, 'layer': 'F.Cu', 'pads': pads}}


def resistor_pack():
    # Dimensions and pin numbering of the imported 128x32 OLED R3.
    contacts = [(str(i+1), x, 0.85) for i, x in enumerate([-1.3, -0.4, 0.4, 1.3])]
    contacts += [(str(i+5), x, -0.85) for i, x in enumerate([1.3, 0.4, -0.4, -1.3])]
    c = imported('R3', 'RESPACK_4X0603', '10K Pack', contacts, 'import:RESISTOR_4PACK')
    unit = c['schematic']['units'][0]
    c['schematic']['units'] = [dict(unit, pins=[{'number': str(i)}, {'number': str(9-i)}])
                               for i in range(1, 5)]
    return c


def test_imported_array_requires_resistor_pairs_package_and_layout(index):
    c = resistor_pack()
    assert match_component(index, c)['oomp_id'] == 'electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin'
    c['schematic']['units'][0]['pins'][1]['number'] = '7'
    assert not match_component(index, c)['accepted']
    c = resistor_pack()
    c['pcb']['pads'][0]['local_position']['x'] += 1.5
    assert not match_component(index, c)['accepted']
    c = resistor_pack()
    c['schematic']['units'][0]['library_id'] = 'import:CAP_4PACK1206'
    assert not match_component(index, c)['accepted']
    c['schematic']['units'] = []
    c['pcb']['value'] = '10K'
    assert not match_component(index, c)['accepted']
    c['pcb']['library_id'] = 'example-import-fps:0603'
    assert 'pad count' in match_component(index, c)['reasons'][0]


def test_header_mounting_conflict_and_override(index):
    c = imported('JP1', '1X02', 'HEADER', [('1', 0, 0), ('2', 2.54, 0)])
    assert not match_component(index, c)['accepted']
    identifier = 'electronic_connector_header_2_54_mm_pitch_through_hole_2_pin'
    assert match_component(index, c, overrides={'JP1': identifier})['oomp_id'] == identifier


def test_native_combined_pack_requires_corresponding_pin_names(index):
    contacts = [(str(i+1), -0.5, y) for i, y in enumerate([-0.75, -0.25, 0.25, 0.75])]
    contacts += [(str(i+5), 0.5, y) for i, y in enumerate([0.75, 0.25, -0.25, -0.75])]
    c = imported('RN1', 'R_Array_Convex_4x0402', '10k', contacts, 'Device:R_Pack04')
    pins = [{'number': str(i), 'name': f'R{i}.1'} for i in range(1, 5)]
    pins += [{'number': str(9-i), 'name': f'R{i}.2'} for i in range(1, 5)]
    c['schematic']['units'][0]['pins'] = pins
    assert match_component(index, c)['oomp_id'] == 'electronic_resistor_array_4_x_0402_convex_10000_ohm_8_pin'
    pins[0]['name'] = 'COM'
    assert not match_component(index, c)['accepted']


def test_qwiic_requires_signal_and_anchor_agreement(index):
    contacts = [('1', -1.5, -2), ('2', -0.5, -2), ('3', 0.5, -2), ('4', 1.5, -2),
                ('NC1', 2.8, 1.675), ('NC2', -2.8, 1.675)]
    c = imported('J4', 'JST04_1MM_RA', 'Qwiic Right Angle', contacts)
    result = match_component(index, c)
    assert (result['oomp_id'], result['identity_scope']) == (JST_SH4, 'generic_family')
    props = c['schematic']['units'][0]['properties']
    props['MPN'] = 'other-connector'
    assert not match_component(index, c)['accepted']
    props.pop('MPN')
    props['Value'] = 'SMD'
    assert not match_component(index, c)['accepted']
    props['Value'] = 'QWIIC_RA'
    for pad in c['pcb']['pads'][-2:]:
        pad['local_position']['y'] = -5.675
    assert not match_component(index, c)['accepted']


def test_imported_passive_values_preserve_decimal_and_power_rating(index):
    c = imported('C1', '0603-NO', '.1uF', [('1', -0.85, 0), ('2', 0.85, 0)])
    assert match_component(index, c)['oomp_id'] == 'electronic_capacitor_0603_100_nano_farad'
    assert parse_resistance_ohms('49.9 1/2W') == 49.9


def test_imported_bat60a_requires_sod323_and_polarity_pads(index):
    c = imported('D1', 'SOD-323', '3A/10V/280mV', [('A', -0.7, 0), ('C', 0.7, 0)],
                 'import:DIODE-SCHOTTKY-BAT60A')
    assert match_component(index, c)['oomp_id'] == 'electronic_diode_schottky_sod_323_infineon_bat60a'
    c['pcb']['pads'][0]['number'] = '1'
    assert not match_component(index, c)['accepted']


def test_vertical_qwiic_requires_compatible_mating_direction(index):
    contacts = [('MP' if name.startswith('tab') else name, point.real, point.imag)
                for name, point in SH4_VERTICAL_LAYOUT.items()]
    c = imported('J1', 'JST04_1MM_VERT', 'Vertical Qwiic Connector', contacts)
    assert match_component(index, c)['oomp_id'] == JST_SH4_VERTICAL
    for pad in c['pcb']['pads']:
        pad['local_position']['y'] *= -1
    assert not match_component(index, c)['accepted']


def test_board_features_require_evidence_in_matching_and_production(index):
    c = imported('PLABEL7', 'PLABEL7', '', [])
    assert match_component(index, c)['status'] == 'not_applicable'
    assert _automatic_skip_reasons(c['reference'], c['pcb'])
    for ref, name in [('PLABEL7', 'PLABEL7'), ('U$4', 'ADXL335-P')]:
        c = imported(ref, name, 'unknown', [('1', 0, 0)])
        assert match_component(index, c)['status'] == 'unmatched'
        assert not _automatic_skip_reasons(ref, c['pcb'])
        del c['pcb']['pads']
        assert match_component(index, c)['status'] == 'unmatched'


def test_plated_probe_pad_precedes_mounting_classification(index):
    part = imported('TP1', 'TP_15TH', 'TEST-POINTTP_15TH_THRU', [('P$1', 0, 0)])
    part['pcb'].update(is_mounting_hole=True)
    part['pcb']['pads'][0].update(type='thru_hole', net='VREF')
    result = match_component(index, part)
    assert result['status'] == 'not_applicable'
    assert result['reasons'] == ['Bare plated test point.']
    assert _automatic_skip_reasons('TP1', part['pcb']) == result['reasons']


def test_ap2127_fixed_voltage_needs_the_correct_pinout(index):
    part = imported('IC1', 'SOT23-5', 'AP2127K-3.3', [(str(i), i, 0) for i in range(1, 6)])
    unit = part['schematic']['units'][0]
    unit['pins'] = [dict(number=str(i), name=name) for i, name in enumerate(('IN', 'GND', 'EN', 'P4', 'OUT'), 1)]
    assert match_component(index, part)['oomp_id'].endswith('diodes_ap2127k_3_3trg1')
    part['pcb']['pads'][3]['net'] = 'FB'
    assert not match_component(index, part)['accepted']
    del part['pcb']['pads'][3]['net']
    unit['properties']['Value'] = 'AP2127K-1.8'
    assert not match_component(index, part)['accepted']


@pytest.mark.parametrize('ref, name, value', [
    ('TP1', 'Keystone_5010_TestPoint_Loop', 'TestPoint'),
    ('SJ1', 'PinHeader_1x02_P2.54mm', 'Jumper_2_NO'),
    ('E1', 'ANT_2450AT18B100', '2.4GHz'),
    ('X1', 'USB-C-16P-2LAYER-PADS', 'USB type C'),
    ('U$2', 'BEAGLEBONE_SHIELD', 'BEAGLEBONE_OUTLINE'),
    ('JP1', 'PADS-8', 'Optional header'),
])
def test_fitted_parts_and_uncertain_footprints_stay_eligible(index, ref, name, value):
    part = imported(ref, name, value, [('1', 0, 0), ('2', 1, 0)])
    assert match_component(index, part)['status'] != 'not_applicable'
    assert not _automatic_skip_reasons(ref, part['pcb'])


def test_identification_mark_requires_an_unconnected_pad(index):
    part = imported('DEV0', 'PRODUCT_IDENT_PASTE_SILK', 'PROD_ID_PASTE_SILK', [('1', 0, 0)])
    assert match_component(index, part)['status'] == 'not_applicable'
    part['pcb']['pads'][0]['net'] = 'VCC'
    assert match_component(index, part)['status'] != 'not_applicable'
    del part['pcb']['pads']
    assert match_component(index, part)['status'] != 'not_applicable'


@pytest.mark.parametrize(('side', 'angle'), [('F.Cu', 90), ('B.Cu', 90)])
def test_led_registration_preserves_cathode(side, angle):
    master = sx.parse('(footprint led (pad "1" smd rect (at -0.75 0)) (pad "2" smd rect (at 0.75 0)))')
    placed = sx.parse(f'(footprint "local:CHIPLED_0603" (layer "{side}") '
                      '(pad "A" smd rect (at 0 0.75)) (pad "C" smd rect (at 0 -0.75)))')
    assert registration(master, placed, 'electronic_led_0603_red') == pytest.approx((0j, angle, 0))
    with pytest.raises(ValueError, match='pad sets'):
        registration(master, placed, 'electronic_diode_sod_123')


def test_legacy_module_preserves_reference_pads_net_and_flags(tmp_path):
    board = tmp_path/'legacy.kicad_pcb'
    board.write_text('(kicad_pcb (module example:R (layer F.Cu) (tstamp abc) (at 5 6) '
                     '(fp_text reference R1) (fp_text value 1k) (attr dnp) '
                     '(pad 1 smd rect (at 0 0) (size 1 1) (layers F.Cu) (net 7 GND))))')
    [fp] = _parse_pcb(board, tmp_path)['footprints']
    assert (fp['reference'], fp['uuid'], fp['value']) == ('R1', 'abc', '1k')
    assert (fp['pads'][0]['net_number'], fp['pads'][0]['net']) == (7, 'GND')
    assert _board_flags(board)['R1']['dnp']
