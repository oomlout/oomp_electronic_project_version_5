"""Conservative repair of a duplicated clock label in a pinned Eagle import."""
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET
import subprocess

from kicad_agents import kicad_sexpr as sx

PROJECT = 'oomp_project_github_freetronics_kit_ten_kit_ten_current'
FILES = {
    'working.brd': 'd58c6f6c1e8e6f364ec4c684deb18ca40c9f4dc09c04fbcceb55b688f130666d',
    'working.sch': '11ad033b26cccc9acfb200ce50544e893ca46f64fd5ce391d0eb123b38bd78b4',
}
CLOCK = 'D13_SCK'
OTHERS = [('H4','6'), ('H5','3'), ('Q1','2')]
PIN = ('IC1','19')
OPEN = 'unconnected-(IC1-PB5(SCK)-Pad19)'


def applies(project, hashes):
    return project == PROJECT and all(hashes.get(k) == v for k,v in FILES.items())


def export(cli, sheet):
    with TemporaryDirectory() as tmp:
        out = Path(tmp)/'nets.xml'
        subprocess.run([str(cli),'sch','export','netlist','--format','kicadxml',
                        '-o',str(out),str(sheet.resolve())], check=True, capture_output=True,
                       creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
        groups = {}
        for n in ET.parse(out).findall('./nets/net'):
            name = n.get('name')
            if not name or name in groups:
                raise ValueError('Missing or ambiguous exported net name')
            groups[name] = sorted((x.get('ref'),x.get('pin')) for x in n.findall('node'))
        return groups


def corrected(before):
    expected = sorted(OTHERS + [PIN])
    if before.get(CLOCK) == expected and OPEN not in before:
        return before
    if before.get(CLOCK) != OTHERS or before.get(OPEN) != [PIN]:
        raise ValueError('Unrecognized KitTen clock net in Eagle conversion')
    result = dict(before)
    del result[OPEN]
    result[CLOCK] = expected
    return result


def relocate(text):
    # Eagle IC1.19 label (220.98,104.14). The import translates by
    # (+22.86,203.2) with inverted Y. Retain one copy at the other endpoint.
    expected = sx.parse(text)
    wire = ['pts',['xy','241.3','99.06'],['xy','259.08','99.06']]
    matches = [x for x in sx.children(expected,'global_label')
               if x[1] == CLOCK and ['at','139.7','144.78','0'] in x]
    if len(matches) != 2 or sum(wire in w for w in sx.children(expected,'wire')) != 1:
        raise ValueError('Clock label or pin wire differs from reviewed geometry')
    label = matches[0]
    next(iter(sx.children(label,'at')))[1:3] = ['243.84','99.06']
    prop, = sx.children(label,'property')
    if prop[1] != 'Intersheetrefs' or ['at','151.9522','144.78','0'] not in prop:
        raise ValueError('Unexpected clock label annotation')
    next(iter(sx.children(prop,'at')))[1:3] = ['256.0922','99.06']
    offset = text.index('(global_label "D13_SCK"\n\t\t(shape bidirectional)\n\t\t(at 139.7 144.78 0)')
    new = text[:offset] + text[offset:].replace('(at 139.7 144.78 0)','(at 243.84 99.06 0)',1).replace(
        '(at 151.9522 144.78 0)','(at 256.0922 99.06 0)',1)
    if sx.parse(new) != expected:
        raise ValueError('Unexpected change outside clock label')
    return new


def restore(cli, converted, project, hashes):
    if not applies(project, hashes):
        raise ValueError('Unreviewed Eagle source')
    sheet = converted/'working.kicad_sch'
    before = export(cli,sheet)
    after = corrected(before)
    if after == before:
        return 'KiCad already preserved IC1.19 on D13_SCK'
    original = sheet.read_bytes()
    try:
        sheet.write_bytes(relocate(original.decode('utf-8').replace('\r\n','\n')).encode('utf-8'))
        if export(cli,sheet) != after:
            raise ValueError('Moving clock label did not restore the exact expected netlist')
    except BaseException:
        sheet.write_bytes(original)
        raise
    return 'Restored KitTen D13_SCK label on IC1.19, checked every exported net'

