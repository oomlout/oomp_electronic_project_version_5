"""Verify single-component breakouts with one logical pin per named copper net."""
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
from xml.etree import ElementTree as ET

from boards.ingestion.legacy_schematic import working as legacy
from kicad_agents import kicad_sexpr as sx


def validate(xml, refs, pcb):
    components = xml.findall('./components/comp')
    footprints = sx.children(pcb,'footprint')
    libraries = xml.findall('./libparts/libpart')
    if len(components)!=1 or len(footprints)!=1 or len(libraries)!=1:
        raise ValueError('Expected exactly one schematic part and footprint')
    ref = components[0].get('ref')
    footprint = footprints[0]
    if (not ref or {r for r in refs if not r.startswith('#')}!={ref} or
            [p[2] for p in sx.children(footprint,'property') if p[1]=='Reference']!=[ref]):
        raise ValueError('Single reference mismatch')
    terminals = {}
    for net in xml.findall('./nets/net'):
        nodes = net.findall('node')
        if len(nodes)!=1 or nodes[0].get('ref')!=ref:
            raise ValueError('Expected one logical pin per net')
        pin = nodes[0].get('pin')
        name = net.get('name')
        if not pin or not name or pin in terminals:
            raise ValueError('Invalid singleton net')
        terminals[pin] = name
    pins = [p.get('num') for p in libraries[0].findall('./pins/pin')]
    if not pins or len(pins)!=len(terminals) or set(pins)!=set(terminals):
        raise ValueError('Missing or repeated exported symbol pins')
    pads = {}
    physical = 0
    for pad in sx.children(footprint,'pad'):
        layers = sx.child(pad,'layers')
        nets = sx.children(pad,'net')
        if pad[2]=='np_thru_hole' or (layers and not any(l.endswith('.Cu') for l in layers[1:])):
            if nets:
                raise ValueError('Unexpected net on non-electrical pad')
            continue
        pin = pad[1]
        if not layers or pin not in terminals or len(nets)!=1 or not nets[0][-1]:
            raise ValueError('Unaccounted copper pad '+str(pin))
        name = nets[0][-1]
        if pads.setdefault(pin,name)!=name:
            raise ValueError('Conflicting repeated pad net')
        # KiCad exports an isolated, unlabelled pin as unconnected even
        # when the PCB routes it to a second pad of the same number.
        if name!=terminals[pin] and not (
                name==f'Net-({ref}-Pad{pin})' and terminals[pin]==f'unconnected-({ref}-Pad{pin})'):
            raise ValueError('Singleton pin label mismatch '+str(pin))
        physical += 1
    if set(pads)!=set(terminals) or len(set(pads.values()))!=len(pads) or physical<=len(pads):
        raise ValueError('Expected isolated pins with repeated physical pads')
    membership = [[(ref,p)] for p in sorted(pads)]
    return dict(references=1,nets=len(pads),connected_pins=len(pads),physical_pads=physical,
                singleton_nets=pads, membership_sha256=hashlib.sha256(json.dumps(membership).encode()).hexdigest())


def upgrade(folder, cli, source, *, validator=validate, review=None):
    if folder.name!='original_converted' or folder.parent.name!='publish':
        raise ValueError('Expected an unpublished legacy project')
    def run(*args):
        subprocess.run([str(cli),*map(str,args)],capture_output=True,check=True,timeout=90,
                       creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
    with tempfile.TemporaryDirectory(prefix='oomp-single-') as tmp:
        work = Path(tmp)
        cache, sheet = work/'cache.kicad_sym', work/'working.kicad_sch'
        project, listing = work/'working.kicad_pro', work/'connections.xml'
        run('sym','upgrade','-o',cache,folder/'working-cache.lib')
        translated, refs = legacy.convert(folder/'working.sch',cache)
        sheet.write_text(translated,encoding='utf8')
        native = folder/'working.kicad_pro'
        if native.is_file():
            raw = native.read_bytes()
            classes = json.loads(raw)['net_settings']['classes']
            if not classes or classes[0]['name']!='Default':
                raise ValueError('Missing native default class')
            project.write_bytes(raw)
        else:
            settings = legacy.project_settings(folder/'working.pro',source)
            project.write_text(json.dumps(settings,indent=2,allow_nan=False)+'\n',encoding='utf8')
        run('sch','export','netlist','--format','kicadxml','-o',listing,sheet)
        pcb = sx.parse((folder/'working.kicad_pcb').read_text('utf8'))
        if not native.exists():
            nets = {n[-1] for n in sx.children(pcb,'net')}
            nets.update(n[-1] for f in sx.children(pcb,'footprint')
                        for pad in sx.children(f,'pad') for n in sx.children(pad,'net'))
            if any(a['pattern'] not in nets for a in settings['net_settings']['netclass_patterns']):
                raise ValueError('Converted net class refers to missing net')
        record = validator(ET.parse(listing),refs,pcb)
        record.update(project_source=native.name if native.exists() else 'working.pro',
                      source_format=(folder/'working.sch').read_bytes().splitlines()[0].decode('ascii'),
                      review=review or 'Single component with repeated physical pads. Pin membership checked against KiCad XML. No continuity test performed.')
        for path in (sheet,project):
            data = path.read_bytes()
            (folder/path.name).write_bytes(data)
            record[path.name] = hashlib.sha256(data).hexdigest()
        (folder/'legacy_sheet.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf8')
        return record
