"""Restore a single Eagle supply rail split into +5V and 5V by KiCad import."""
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET
from kicad_agents import kicad_sexpr as sx
from .eagle_labels import export


CASES={
 'oomp_project_github_freetronics_hbridge_hbridge_current':(
  'd6bdfbadf27c9471c2d3ee4c2a81f999211580330371358e7d2bdbe10c3bdc99',
  '18121e365f8de32146aa16b500988fc7c36e62375bb9d068ce9c52e8db2bbaf5','+5V',15,2),
 'oomp_project_github_freetronics_step_duino_stepduino_current':(
  '517c00fd11021316ceb8e0b1e963ef5c9c244ca1e5892dc9d201feb971aff959',
  '29710bb6c416189f09c5973f2c380fc87251216e668617f8f59464d034f6a8f4','5V',48,28),
}


def applies(name,records):
    return name in CASES and CASES[name][:2]==(records.get('working.brd'),records.get('working.sch'))


def corrected(groups,rail,pads):
    other='5V' if rail=='+5V' else '+5V'
    if groups.get(rail)==pads and other not in groups:return groups
    if not groups.get(rail) or not groups.get(other) or sorted(groups[rail]+groups[other])!=pads:
        raise ValueError('Imported supply partition does not reproduce original pads')
    expected=dict(groups)
    expected.pop(other)
    expected[rail]=pads
    return expected


def patch(text,rail,count):
    other='5V' if rail=='+5V' else '+5V'
    expected=sx.parse(text)
    changed=0
    for symbol in sx.children(expected,'symbol'):
        if not sx.property_value(symbol,'Reference').startswith('#'):continue
        for p in sx.children(symbol,'property'):
            if p[1]=='Value' and p[2]==other:
                p[2]=sx.q(rail)
                changed+=1
    if changed!=count:raise ValueError('Review Eagle power symbol count')
    result=text.replace('(property "Value" "'+other+'"','(property "Value" "'+rail+'"')
    if sx.parse(result)!=expected:raise ValueError('A non-supply property would change')
    return result


def restore(cli,folder,original,project,records):
    from boards.definitions.sources.working import checksum
    if not applies(project,records):raise ValueError('Unreviewed source rail')
    _,_,rail,count,changes=CASES[project]
    for name in ('working.brd','working.sch'):
        if checksum(original/name)!=records[name]:raise ValueError('Changed original supply evidence')
    group={'5V','+5V'}
    sheets=[s for s in ET.parse(original/'working.sch').findall('.//nets/net') if s.get('name') in group]
    signals=[s for s in ET.parse(original/'working.brd').findall('.//signals/signal') if s.get('name') in group]
    if [s.get('name') for s in sheets]!=[rail] or [s.get('name') for s in signals]!=[rail]:
        raise ValueError('Source has more than one rail')
    pads=sorted((c.get('element'),c.get('pad')) for c in signals[0].findall('contactref'))
    if len(pads)!=count or len(set(pads))!=count:raise ValueError('Unexpected source rail size')
    schematic=folder/'working.kicad_sch'
    before=export(cli,schematic)
    after=corrected(before,rail,pads)
    if before==after:return 'Imported supply already matches Eagle'
    data=patch(schematic.read_bytes().decode('utf8'),rail,changes)
    with TemporaryDirectory(prefix='oomp-rail-') as temp:
        trial=Path(temp)/schematic.name
        trial.write_bytes(data.encode('utf8'))
        if export(cli,trial)!=after:raise ValueError('Unexpected change to imported netlist')
    original_bytes=schematic.read_bytes()
    try:
        schematic.write_bytes(data.encode('utf8'))
        if export(cli,schematic)!=after:raise ValueError('Recheck converted project supply')
    except BaseException:
        schematic.write_bytes(original_bytes)
        raise
    return f'Restored Eagle {rail} on {count} pads and verified every exported net'

