"""Build render-only assemblies from accepted OOMP placements and shared catalogue models."""
import cmath
from collections import defaultdict
import copy
from functools import lru_cache
import hashlib
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from project_config import ROOT
from . import kicad_sexpr as sx
from .kicad_processing_agent import _position
from .pad_registration import JST_SH4, fit_pads, sh4_centres
from .kicad_cli import find_kicad_cli, installation_directories
from .work_queue import load_json, save_json


def blender_executable():
    explicit = os.environ.get('BLENDER_CLI')
    if explicit:
        return explicit
    found = shutil.which('blender')
    if found:
        return found
    base = Path(os.environ.get('ProgramFiles', 'C:/Program Files')) / 'Blender Foundation'
    installations = sorted(base.glob('Blender */blender.exe'),
                           key=lambda p: [int(i) for i in re.findall(r'\d+', p.parent.name)], reverse=True)
    if installations:
        return str(installations[0])
    raise FileNotFoundError('Install Blender or set BLENDER_CLI to its executable')


def inside(root, relative):
    root = root.resolve()
    path = (root / relative).resolve()
    if not path.is_relative_to(root):
        raise ValueError(f'Catalogue path escapes its source: {relative}')
    return path


def file_hash(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def library_roots():
    override = os.environ.get('OOMP_KICAD_3DMODEL_DIR')
    if override:
        return [Path(override)]
    return [base / sub for base in installation_directories() for sub in ('share/kicad/3dmodels', 'share/3dmodels')] + [
        Path('/usr/share/kicad/3dmodels')]


def approved(component):
    match = component.get('oomp') or {}
    return match.get('oomp_id') if match.get('status') == 'matched' and match.get('accepted') is True else None


def pad_groups(footprint):
    positions = defaultdict(list)
    for pad in sx.children(footprint, 'pad'):
        at = sx.child(pad, 'at')
        if pad[1] and at:
            positions[str(pad[1])].append(complex(float(at[1]), float(at[2])))
    return positions


def _single_header_axes(footprint, kind):
    """Register the plated centre and all four measured body faces, in local axes."""
    pads = list(sx.children(footprint, 'pad'))
    if (len(pads) != 1 or pads[0][1:3] != ['1','thru_hole']
            or sx.value(pads[0], 'drill') not in ('1','1.016')
            or pad_groups(footprint) != {'1':[0j]}):
        raise ValueError('Expected a centred 1 mm header drill')
    layer = 'F.SilkS' if kind == '1X01' else 'F.Fab'
    if kind == 'PINHEADER_1X01_P2.54MM_VERTICAL' and sx.value(footprint,'layer') == 'B.Cu':
        layer = 'B.Fab'
    lines = [p for p in sx.children(footprint,'fp_line') if sx.value(p,'layer') == layer]
    if len(lines) != (8 if kind == '1X01' else 5):
        raise ValueError('Unexpected single header outline')
    anchors = {'pin': 0j}
    endpoints = defaultdict(int)
    for line in lines:
        a,b = [complex(*map(float,sx.child(line,field)[1:3])) for field in ('start','end')]
        for pt in (a,b):
            if not (abs(pt.real)<=1.27 and abs(pt.imag)<=1.27):
                raise ValueError('Header outline outside reviewed envelope')
            endpoints[pt]+=1
        # Only sides crossing an axis constrain that axis. Ignore corner chamfers.
        if a.real==b.real and a.imag*b.imag<0:
            anchors['left' if a.real<0 else 'right']=complex(a.real,0)
        if a.imag==b.imag and a.real*b.real<0:
            anchors['top' if a.imag<0 else 'bottom']=complex(0,a.imag)
    if (len(endpoints)!=len(lines) or set(endpoints.values())!={2} or len(anchors)!=5
            or set(anchors.values())!={0j,1.27,-1.27,1.27j,-1.27j}):
        raise ValueError('Missing closed 2.54 mm header outline')
    return anchors


def registration(master, placed, identifier=''):
    """Fit numbered pad centres by rigid rotation and translation in footprint-local mm."""
    groups = pad_groups(placed)
    footprint = str(placed[1]).split(':')[-1].upper()
    back = sx.value(placed, 'layer') == 'B.Cu'
    if (identifier == 'electronic_connector_header_2_54_mm_pitch_through_hole_1_pin'
            and footprint in ('1X01','PINHEADER_1X01_P2.54MM_VERTICAL')
            and (sx.value(placed,'layer')=='F.Cu' or back and footprint=='PINHEADER_1X01_P2.54MM_VERTICAL')
            and str(master[1])==identifier):
        return fit_pads(_single_header_axes(master,'master'),_single_header_axes(placed,footprint))
    if identifier == JST_SH4 and footprint in ('JST_SH4', 'JST04_1MM_RA'):
        return fit_pads(sh4_centres(pad_groups(master)), sh4_centres(groups), back)
    if (re.fullmatch(r'electronic_led_0603(?:_(?:blue|green|red|white|yellow))?', identifier)
            and (footprint in ('LED-0603', 'CHIPLED_0603', 'CHIPLED_0603_NOOUTLINE')
                 or (re.fullmatch(r'C0603(?:_\d+)?', footprint)
                     and groups.get('A')==[.75j] and groups.get('C')==[-.75j]))
            and set(groups) == {'A', 'C'} and all(len(p) == 1 for p in groups.values())):
        groups = {'1': groups['C'], '2': groups['A']}
    # OOMP LED_0805_2012Metric has cathode on 1. Check both Eagle lands
    # before fitting the package. Do not infer polarity from axis order.
    if (identifier == 'electronic_led_0805' and footprint == 'CHIPLED_0805'
            and groups == {'A': [1.05j], 'C': [-1.05j]}
            and all(p[2]=='smd' and sx.child(p, 'size')==['size','1.2','1.2']
                    for p in sx.children(placed, 'pad'))):
        groups = {'1': groups['C'], '2': groups['A']}
    source = {k: sum(v)/len(v) for k, v in pad_groups(master).items()}
    target = {k: sum(v)/len(v) for k, v in groups.items()}
    return fit_pads(source, target, back)


def part_model(parts, identifier, binding=None):
    """Return a footprint, its model transforms and every file affecting the decision."""
    if Path(identifier).name != identifier or identifier in ('.', '..'):
        raise ValueError('Invalid matched OOMP ID')
    part = inside(parts, identifier)
    library = part / 'data/kicad'
    assets = [library / variant / (identifier+'.kicad_mod') for variant in ('machine_solder', 'hand_solder')]
    display = part/'data/display_render/manifest.json'
    inputs = [*assets, display]
    # The electronics header generator uses an explicit pin lattice centred on X.
    # Its mating ends face -Y; the +Y end goes through the PCB.
    native = part/'data/model_3d.step'
    provenance = part/'data/model_3d_source.json'
    inputs.extend([native, provenance])
    native_info = load_json(provenance, {})
    if (binding is None and native.is_file() and
            native_info.get('orientation', '').startswith('Contacts lie along Y; count from negative X.') and
            not native_info.get('removed') and not native_info.get('long_pin') and
            re.fullmatch(r'electronic_connector_header_2_54_mm_pitch_through_hole_\d+_pin', identifier)):
        count, pitch = native_info['positions'], float(native_info['pitch_mm'])
        master = ['footprint', sx.q(identifier)]
        for pin in native_info['retained']:
            master.append(['pad', str(pin), 'thru_hole', 'circle', ['at', str((pin-(count+1)/2)*pitch), '0']])
        node = ['model', sx.q(native.as_posix()), ['offset', ['xyz','0','0',str(pitch/2)]],
                ['scale',['xyz','1','1','1']], ['rotate', ['xyz','90','0','0']]]
        return master, [(node, native, native.relative_to(parts.parent).as_posix())], inputs, ''
    footprint = next((p for p in assets if p.is_file()), None)
    if footprint is None:
        return None, [], inputs, 'No OOMP footprint for placement'
    master = sx.parse(footprint.read_text(encoding='utf-8'))
    appearance = load_json(display, {})
    spec = appearance.get('model') or {}
    models = []
    if binding is not None:
        path = inside(parts.parent, binding['path'])
        inputs.append(path)
        if not path.is_file() or file_hash(path) != binding['sha256']:
            return master, [], inputs, 'Reviewed STEP missing or checksum changed'
        if path.suffix.lower() not in ('.step', '.stp'):
            raise ValueError('Reviewed assembly model must be STEP')
        node = ['model', sx.q(path.as_posix())]
        for key, default in [('offset', [0]*3), ('rotate', [0]*3), ('scale', [1]*3)]:
            values = binding.get(key, default)
            if len(values) != 3 or not all(math.isfinite(float(v)) for v in values):
                raise ValueError(f'Invalid reviewed {key} for {identifier}')
            node.append([key, ['xyz', *map(str, values)]])
        return master, [(node, path, binding['path'])], inputs, ''
    for original in sx.children(master, 'model'):
        name = str(original[1]).replace('\\', '/')
        prefix = re.fullmatch(r'\$\{(?:KICAD\d*_3DMODEL_DIR|KISYS3DMOD)\}/(.+)', name)
        if prefix:
            relative = Path(prefix[1])
            roots = library_roots()
        elif name.startswith('${KIPRJMOD}/'):
            relative = Path(name.split('/', 1)[1])
            roots = [part, footprint.parent]
        elif not Path(name).is_absolute() and '$' not in name:
            relative = Path(name)
            roots = [footprint.parent, part]
        else:
            return master, [], inputs, 'OOMP footprint model path is unresolved'
        if relative.suffix.lower() == '.wrl':
            relative = relative.with_suffix('.step')
        if relative.suffix.lower() not in ('.step', '.stp'):
            return master, [], inputs, 'OOMP footprint needs a STEP model'
        candidates = [inside(root, relative) for root in roots]
        inputs.extend(candidates)
        path = next((p for p in candidates if p.is_file()), None)
        if path is None:
            return master, [], inputs, 'OOMP model file unavailable'
        if str(spec.get('relative_path', '')).replace('\\', '/') == relative.as_posix() and spec.get('sha256'):
            if file_hash(path) != spec['sha256']:
                return master, [], inputs, 'OOMP display model checksum differs'
        node = copy.deepcopy(original)
        node[1] = sx.q(path.as_posix())
        models.append((node, path, relative.as_posix()))
    return master, models, inputs, '' if models else 'No model assigned by OOMP'


def _hand_solder_fit(parts, identifier, master, placed):
    """Use the catalogue's hand-solder land pattern only for the same model and placement."""
    families = {
        'R_0603_HANDSOLDERING': r'electronic_resistor_0603_[0-9_]+ohm',
        'C_0805_HANDSOLDERING': r'electronic_capacitor_0805_[0-9_]+(?:pico|nano|micro)_farad',
    }
    required = families.get(str(placed[1]).split(':')[-1].upper())
    if not required or not re.fullmatch(required,identifier):
        raise ValueError('Unreviewed hand-solder body')
    library = inside(parts,identifier+'/data/kicad')
    machine = inside(library,'machine_solder/'+identifier+'.kicad_mod')
    hand = inside(library,'hand_solder/'+identifier+'.kicad_mod')
    if not hand.is_file() or not machine.is_file() or sx.parse(machine.read_text('utf8')) != master:
        raise ValueError('Missing machine or hand-solder footprint')
    alternate = sx.parse(hand.read_text('utf8'))
    nodes = sx.children(master,'model')
    if not nodes or sx.children(alternate,'model') != nodes:
        raise ValueError('Model or transform differs across land patterns')
    for fp in (master,alternate,placed):
        pads = sx.children(fp,'pad')
        if (len(pads) != 2 or {pad[1] for pad in pads} != {'1','2'}
                or any(pad[2]!='smd' for pad in pads)):
            raise ValueError('Expect exactly two numbered SMD terminals')
        positions = pad_groups(fp)
        if abs(positions['1'][0]+positions['2'][0])>1e-6:
            raise ValueError('Off-centre SMD lands')
    return registration(alternate,placed,identifier)


def model_inputs(board, model_parts):
    if model_parts is None or not Path(model_parts).is_dir():
        raise FileNotFoundError('Blender assembly requires the electronics parts directory; use --model-parts')
    project = load_json(board/'data/generated_data/project.json')
    choices = board/'data/blender/model_bindings.json'
    bindings = load_json(choices, {})
    yield choices
    ids = {approved(c) for c in project['components'] if c.get('pcb')} - {None}
    for identifier in sorted(ids):
        yield from part_model(Path(model_parts), identifier, bindings.get(identifier))[2]


def prepare_board(board, parts, target):
    source = board/'data/kicad_file.kicad_pcb'
    pcb = sx.parse(source.read_text(encoding='utf-8'))
    data = load_json(board/'data/generated_data/project.json')
    bindings = load_json(board/'data/blender/model_bindings.json', {})
    components = defaultdict(list)
    for component in data['components']:
        if component.get('pcb'):
            components[component['reference']].append(component)

    @lru_cache(None)
    def resolve(identifier):
        return part_model(parts, identifier, bindings.get(identifier))

    rows = []
    for fp in sx.children(pcb, 'footprint') + sx.children(pcb, 'module'):
        fp[:] = [item for item in fp if sx.tag(item) != 'model']
        ref = sx.property_value(fp, 'Reference') or next(
            (str(t[2]) for t in sx.children(fp, 'fp_text') if t[1]=='reference'), '')
        uid = sx.value(fp, 'uuid', sx.value(fp, 'tstamp'))
        candidates = components.get(ref, [])
        if len(candidates) > 1:
            candidates = [c for c in candidates if uid and c['pcb'].get('uuid') == uid]
        component = candidates[0] if len(candidates) == 1 else {}
        identifier = approved(component)
        row = {'reference': ref, 'footprint_uuid': uid, 'oomp_id': identifier, 'status': 'unmatched'}
        rows.append(row)
        attributes = sx.child(fp, 'attr') or []
        value = str((component.get('pcb') or {}).get('value', '')).strip().upper()
        if ('dnp' in attributes or value in ('DNF', 'DNP') or
                (component.get('pcb') or {}).get('is_mounting_hole') or
                (component.get('oomp') or {}).get('status') == 'not_applicable'):
            row['status'] = 'excluded'
            continue
        if not identifier:
            continue
        master, models, _, reason = resolve(identifier)
        if reason:
            row.update(status='missing_model', reason=reason)
            continue
        try:
            try:
                delta, spin, residual = registration(master, fp, identifier)
            except ValueError as original:
                if identifier in bindings:
                    raise
                try:
                    delta, spin, residual = _hand_solder_fit(parts, identifier, master, fp)
                except ValueError:
                    raise original
                row['registration_footprint'] = 'hand_solder'
        except ValueError as error:
            row.update(status='placement_review', reason=str(error))
            continue
        position = _position(fp)
        transform = sx.child(fp, 'transform') or []
        scale = sx.child(transform, 'scale')
        if scale and tuple(map(float, scale[1:])) != (1, 1):
            row.update(status='placement_review', reason='Non-unit footprint transform')
            continue
        angle = position['rotation']
        origin = complex(position['x'], position['y']) + delta * cmath.exp(-1j * math.radians(angle))
        # Attach the model to a render-only footprint in its verified coordinate frame.
        # KiCad applies the side flip, board thickness and model-local XYZ transforms.
        native_header = models[0][2].endswith('/data/model_3d.step') and re.fullmatch(
            r'electronic_connector_header_2_54_mm_pitch_through_hole_\d+_pin', identifier)
        carrier_name = ('oomp_header_' if native_header else 'model_') + ref
        carrier = ['footprint', sx.q('OOMP:'+identifier), ['layer', sx.q(sx.value(fp, 'layer'))],
                   ['at', f'{origin.real:.7f}', f'{origin.imag:.7f}', f'{angle-spin:.7f}'],
                   ['property', sx.q('Reference'), sx.q(carrier_name), ['at','0','0'],
                    ['layer', sx.q('F.Fab')], ['hide','yes']]]
        for node, _, _ in models:
            carrier.append(node)
        pcb.append(carrier)
        row.update(status='placed', side=sx.value(fp, 'layer'), pad_error_mm=residual,
                   models=[{'path': label, 'sha256': file_hash(path)} for _, path, label in models])
    target.write_text(sx.document(pcb), encoding='utf-8')
    return {'project': board.name, 'board_sha256': file_hash(source),
            'model_source': parts.parent.name, 'placements': rows,
            'counts': {status: sum(row['status']==status for row in rows) for status in
                       ['placed', 'excluded', 'unmatched', 'missing_model', 'placement_review']}}


def run_checked(command, timeout):
    run = subprocess.run(command,
                         creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
                         capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout)
    if run.returncode:
        raise RuntimeError((run.stderr+'\n'+run.stdout)[-4000:])
    return run.stdout + run.stderr


def export_assembly(board, model_parts, cache):
    cache.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=cache) as tmp:
        source = Path(tmp)/'assembly.kicad_pcb'
        output = Path(tmp)/'assembly.glb'
        coverage = prepare_board(board, Path(model_parts), source)
        log = run_checked([find_kicad_cli(), 'pcb', 'export', 'glb', '--include-pads', '--include-tracks', '--include-soldermask',
                           '--include-silkscreen', '-o', str(output), str(source)], 1200)
        if not output.is_file() or output.stat().st_size < 24 or re.search(
                r'(?im)^.*(?:failed to (?:read|load)|could not (?:read|load)|cannot find).*model', log):
            raise RuntimeError('Incomplete KiCad assembly export: '+log[-2000:])
        output.replace(cache/'assembly.glb')
        save_json(board/'data/blender/coverage.json', coverage)


def render_studio(board, cache):
    with tempfile.TemporaryDirectory(dir=cache) as tmp:
        image = Path(tmp)/'studio.png'
        run_checked([blender_executable(), '--background', '--factory-startup', '--python-exit-code', '1',
                     '--python', str(ROOT/'kicad_agents/blender_studio.py'), '--', str(cache/'assembly.glb'),
                     str(ROOT/'styles/blender_studio.json'), str(image)], 1800)
        from PIL import Image
        with Image.open(image) as result:
            result.verify()
        destination = board/'images/pcb_studio.png'
        destination.parent.mkdir(exist_ok=True)
        image.replace(destination)
