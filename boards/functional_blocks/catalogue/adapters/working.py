"""Connector and land-pattern evidence, including fan-outs and mirrored contacts."""
from collections import defaultdict
from math import dist
from ..ledger.working import HERE,read,check
DATA=read(HERE/'adapters/overrides.yaml')


def prepare(row,parts,issues):
    info=DATA.get(row['short'],{})
    check(set(info.get('refs',{}))<=parts.keys(),'adapter reference drift')
    for kind in ('conflict','downgrade'):
        for r,detail in info.get(kind,{}).items():
            c=parts[r]
            c['match_warning']=detail
            if c['oomp_id']:
                c.update(candidate_id=c['oomp_id'],oomp_id=None)
            if kind=='conflict':
                issues.append(r+' '+detail)
    from ..overlay.working import TARGETS
    if 'hold' in info and row['short'] not in TARGETS:
        issues.append(info['hold'])
    if not parts and not info.get('mechanical') and not issues:
        issues.append('Electrical function unresolved without terminals')
    return info
import re

PARTS=[
 ('analog/comparator',r'LM339|LM393|MCP65\d+'),
 ('analog/amplifier',r'TS922|MCP60\d+|LMV35\d'),
 ('communication/one_wire_bridge',r'DS248\w+'),
 ('communication/i2c_buffer',r'LTC4311|PCA951\w*|TCA951\w*'),
 ('communication/i2c_multiplexer',r'(?:PCA|TCA)954\w*'),
 ('communication/can_bus',r'TJA105\w+|MCP256\w+'),
 ('power_supply/charge_pump',r'AP3602'),
 ('drive/haptic',r'DRV260\w+'),
 ('memory/fram',r'MB85\w+|GENERICSPIFRAM'),
 ('memory/flash',r'GENERICSPIFLASH'),
 ('sensor/environmental',r'MPL115\w+|MAX6675|HIH613\w*'),
 ('sensor/optical',r'TSMP960\w+|GA1A1\w+'),
 ('input/joystick',r'JOYSTICK'),
 ('input/touch',r'TSC2046\w+'),
 ('clock/timer',r'TPL511\w+'),
 ('clock/oscillator',r'DS1077'),
 ('analog/multiplexer',r'MUX74HC40\w+'),
 ('battery/coin_cell',r'BATTERYCR2\w*|CR20\d+'),
 ('connector/flex',r'FPC|FFC|DSTOUCHCONNECT'),
 ('connector/modular',r'RJ11|RJ45'),
 ('connector/controller',r'WIICHUCK'),
 ('connector/power',r'COMPUTERPERIPHERAL|ATXPOWER'),
 ('connector/header',r'M0[1-9]SIP|M06POLAR|M0[1-9]PTH|HEADER|PINHD|PINHEADER|CONN0\d+'),
 ('analog/potentiometer',r'POTENTIOMETER|TRIMPOT'),
 ('configuration/strap',r'SOLDERJUMPER|JUMPERSMT'),
 ('analog/ferrite',r'FERRITE'),
 ('mechanical/fiducial',r'FIDUCIAL')]
RULES=[(path,re.compile(pat)) for path,pat in PARTS]
PACKAGE=re.compile(r'(?:QFN|TQFP|TSSOP|SSOP|SOIC|SOT|BREAKOUTS48PIN|SOP\d+)')
ADAPTERS={'77f3f6','ff3378','f1c482','d72ba7','a2d020'}


def classify(r,c,path):
    text=' '.join(str(c.get(k) or '').split(':')[-1].upper() for k in ('value','symbol'))
    tokens=re.sub('[^A-Z0-9]','',text)
    if path.startswith(('unresolved','connector/contact')):
        for name,pattern in RULES:
            if pattern.search(tokens):
                return name
        if r.startswith(('VR','RV')):
            return 'analog/potentiometer'
        if r.startswith('RSHUNT'):
            return 'sensor/current/shunt'
    if 'FPC' in text and path.startswith('connector/'):
        return 'connector/flex'
    return path


def fanout(row,parts,roles):
    if row['wave']!='D':
        return False
    candidates=[r for r in parts if not roles[r].startswith(('connector/','test/','mechanical/'))]
    if row['short'] in DATA and DATA[row['short']].get('pattern')!='passive_adapter':
        return False
    if not candidates or not any(v.startswith('connector/') for v in roles.values()):
        return False
    explicit=row['short'] in ADAPTERS
    if not explicit and not all(r.startswith('U') and PACKAGE.search(re.sub('[^A-Z0-9]','',parts[r]['value'].upper())) for r in candidates):
        return False
    contacts={p['net'] for r in parts if roles[r].startswith('connector/') for p in parts[r]['pins'] if p['net']}
    if not contacts or any(not any(p['net'] in contacts for p in parts[r]['pins']) for r in candidates):
        return False
    for r in candidates:
        roles[r]='connector/package_lands'
        c=parts[r]
        if c.get('oomp_id'):
            c.update(match_warning='Device library footprint on an adapter, assembly unverified',
                     candidate_id=c['oomp_id'],oomp_id=None)
    return True


def mappings(d):
    links=defaultdict(list)
    for ref,part in d['components'].items():
        for pin in part['pins']:
            name=pin['net']
            if name and not name.startswith('unconnected-'):
                links[name].append([ref,pin['pin']])
    result={}
    for b in d['blocks']:
        if not b['category_path'].startswith('connector/'):
            continue
        for ref in [b['primary'],*b['supporting']]:
            part=d['components'][ref]
            points={p['number']:p['xy_mm'] for p in part['pads'] if p['number']}
            steps=[]
            for label in sorted(points):
                found=re.fullmatch(r'(P\$)?(\d+)',str(label))
                if found:
                    other=(found[1] or '')+str(int(found[2])+1)
                    if other in points:
                        steps.append([label,other,round(dist(points[label],points[other]),4)])
            result[ref]=dict(scope='Adjacent numbered pad centre distances, mm. Not nominal pitch or continuity.',
                separations_mm=steps,
                peers={p['pin']:[x for x in links.get(p['net'],[]) if x[0]!=ref] for p in part['pins']})
    return result
