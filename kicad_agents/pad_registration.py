"""Footprint-local pad geometry shared by identity checks and 3D placement."""
import cmath
import math


JST_SH4 = 'electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb'
JST_SH4_VERTICAL = 'electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_4_pin_jst_bm04b_srss_tb'
# Local millimetres from the OOMP machine-solder footprints. Both mounting
# tabs constrain which side of the contact row the connector opens towards.
SH4_LAYOUT = {'1': -1.5-2j, '2': -0.5-2j, '3': 0.5-2j, '4': 1.5-2j,
              'tab1': -2.8+1.875j, 'tab4': 2.8+1.875j}
SH4_VERTICAL_LAYOUT = {'1': -1.5+1.325j, '2': -0.5+1.325j, '3': 0.5+1.325j, '4': 1.5+1.325j,
                       'tab1': -2.8-1.2j, 'tab4': 2.8-1.2j}


def sh4_centres(groups):
    contacts = {str(n) for n in range(1, 5)}
    anchors = set(groups) - contacts
    if anchors not in ({'MP'}, {'NC1', 'NC2'}, {'MT1', 'MT2'}):
        raise ValueError('Unrecognized JST SH mounting pads')
    if any(len(groups.get(key, [])) != 1 for key in contacts):
        raise ValueError('Expected four separate JST SH contacts')
    points = {key: groups[key][0] for key in contacts}
    for n in range(1, 4):
        pitch = abs(points[str(n+1)] - points[str(n)])
        if abs(pitch - 1.0) > 0.05:
            raise ValueError('JST SH contacts require 1 mm pitch')
    tabs = [p for key in anchors for p in groups[key]]
    if len(tabs) != 2:
        raise ValueError('Expected two separate JST SH mounting pads')
    points['tab1'], points['tab4'] = sorted(tabs, key=lambda p: abs(p-points['1']))
    return points


def array_layout(size):
    # Pin pairs 1/8 through 4/5 span opposite rows.
    half_width, pitch = {'0603': (0.9, 0.8), '0402': (0.5, 0.5)}[size]
    points = {}
    for i in range(4):
        y = (i-1.5)*pitch
        points[str(i+1)] = complex(-half_width, y)
        points[str(8-i)] = complex(half_width, y)
    return points


def fit_pads(source, target, back=False):
    """Fit actual numbered centres using a rigid transform with a 0.25 mm limit."""
    if len(source) < 2 or source.keys() != target.keys():
        raise ValueError('Numbered pad sets do not establish placement')
    if back:
        source = {key: point.conjugate() for key, point in source.items()}
    a, b = sum(source.values())/len(source), sum(target.values())/len(target)
    moment = sum((target[k]-b) * (source[k]-a).conjugate() for k in source)
    if abs(moment) < 1e-8:
        raise ValueError('Degenerate pad layout')
    rotation = moment/abs(moment)
    offset = b - a * rotation
    error = max(abs(source[k]*rotation + offset - target[k]) for k in source)
    if error > 0.25 or not math.isfinite(error):
        raise ValueError(f'Pad registration differs by {error:.3f} mm')
    return offset, math.degrees(cmath.phase(rotation)), round(error, 4)
