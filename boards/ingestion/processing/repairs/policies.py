"""Translate literal class memberships and recover explicitly stored PCB defaults."""
import json
import re
import tempfile
from pathlib import Path

from boards.ingestion.legacy_schematic.working import project_settings
from kicad_agents import kicad_sexpr as sx

DEFAULT_FIELDS = {'clearance':'Clearance','trace_width':'TrackWidth',
                  'via_dia':'ViaDiameter','via_drill':'ViaDrill',
                  'uvia_dia':'uViaDiameter','uvia_drill':'uViaDrill'}


def applies(raw, pro):
    if b'(net_class ' not in raw:
        return False
    sections = re.findall(rb'(?m)^\[pcbnew/Netclasses/([^]]+)\]', pro)
    if sections and b'Default' not in sections and not re.search(rb'(?m)^Name=Default\r?$',pro):
        return True
    for net in re.findall(rb'\(add_net "([^"\r\n]+)"\)', raw):
        if (re.fullmatch(rb"[a-zA-Z0-9_./+'() ~-]+",net)
                and not re.fullmatch(rb'(?:[+a-zA-Z0-9_./-]+|Net-[(][A-Za-z0-9_-]+-Pad[0-9]+[)])',net)):
            return True
    return False


def settings(pro, source, board):
    groups = sx.children(sx.parse(source.read_text('utf-8-sig')), 'net_class')
    if (not groups or groups[0][1] != 'Default'
            or len({group[1] for group in groups}) != len(groups)):
        raise ValueError('Expected source PCB classes including Default')
    tree = sx.parse(board.read_text('utf8'))
    nets = {n[-1] for n in sx.children(tree,'net')}
    nets.update(n[-1] for f in sx.children(tree,'footprint')
                for pad in sx.children(f,'pad') for n in sx.children(pad,'net'))
    # Preserve every assignment. Do not map a wildcard or absent name by inference.
    assignments = {}
    for group in groups:
        if group[1] == 'Default':
            continue
        for _, name in sx.children(group,'add_net'):
            if (name in assignments or name not in nets or name.strip() != name or
                    not re.fullmatch(r"[a-zA-Z0-9_./+'() ~-]+",name) or
                    sum(n.casefold()==name.casefold() for n in nets) != 1):
                raise ValueError('Missing or ambiguous literal class member '+repr(name))
            assignments[name] = group[1]
    text = pro.read_text('utf-8-sig')
    restored = False
    if ('[pcbnew/Netclasses/' in text and not re.search(r'(?m)^Name=Default$', text)):
        policy = dict(Name='Default')
        for item in groups[0][3:]:
            if item[0] == 'add_net':
                continue
            key, value = item
            if key not in DEFAULT_FIELDS or DEFAULT_FIELDS[key] in policy or not re.fullmatch(r'\d+(?:\.\d+)?', value):
                raise ValueError('Invalid default class field '+key)
            policy[DEFAULT_FIELDS[key]] = value
        if len(policy) != 1+len(DEFAULT_FIELDS):
            raise ValueError('Incomplete source default class')
        pos = text.index('[pcbnew/Netclasses/')
        text = text[:pos]+'[pcbnew/Netclasses/Default]\n'+''.join(f'{k}={v}\n' for k,v in policy.items())+text[pos:]
        restored = True
    with tempfile.TemporaryDirectory(prefix='oomp-classes-') as temp:
        pro_copy, policies = Path(temp)/'project.pro', Path(temp)/'classes.kicad_pcb'
        pro_copy.write_text(text,encoding='utf8')
        # Standard policy and unit checks still apply. Membership was checked
        # separately against the actual converted board, including literal spaces.
        rules = [[*g[:3],*(x for x in g[3:] if x[0]!='add_net')] for g in groups]
        policies.write_text(sx.document(['kicad_pcb',*rules]),encoding='utf8')
        result = project_settings(pro_copy, policies)
    config = result['net_settings']
    if sorted(x['name'] for x in config['classes']) != sorted(g[1] for g in groups):
        raise ValueError('Mismatched legacy net classes')
    config['netclass_patterns'] = [dict(netclass=group,pattern=name) for name,group in assignments.items()]
    return result, dict(literal_assignments=len(assignments), pcb_default=restored)


def upgrade(convert, folder, cli, source):
    project = folder/'working.kicad_pro'
    if project.exists() or folder.name!='original_converted' or folder.parent.name!='publish':
        raise ValueError('Expected a legacy project in unpublished staging')
    config, details = settings(folder/'working.pro',source,folder/'working.kicad_pcb')
    project.write_text(json.dumps(config,indent=2,allow_nan=False)+'\n',encoding='utf8')
    result = convert(folder,cli,source)
    if json.loads(project.read_bytes()) != config:
        raise ValueError('Project policy drift')
    result.update(project_source='working.pro', class_validation=details)
    (folder/'legacy_sheet.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    return result
