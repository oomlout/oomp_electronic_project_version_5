"""Restore the omitted Eagle Nets layer declaration only for the reviewed ACS72X pair."""
from hashlib import sha256
from xml.etree import ElementTree as ET
from kicad_agents import kicad_sexpr as sx
from .eagle_labels import export

BOARD = 'oomp_project_github_watterott_acs72_x_breakout_acs72_x_breakout_current'
PIN = {
    'working.brd':'e7a2f59af528ff23a3e31aa72496ac01de463e64a3b82b3d9c05b29ddcf9a82d',
    'working.sch':'9ea90d040ab70675a42fb16f30ee95a1536b75e4e07db89bbfd62d97782059f7',
}
REFS = {'P+':'P+0','P-':'P-0','C2A':'C2A0','C2B':'C2B0'}


def applies(name, hashes):
    return name == BOARD and all(hashes.get(f) == h for f,h in PIN.items())


def restore(folder):
    # Only called inside the temporary import directory. No contact, wire,
    # symbol, signal or drawing item is added or changed.
    sheet = folder/'working.sch'
    pcb = folder/'working.brd'
    data = sheet.read_bytes()
    copper = pcb.read_bytes()
    if sha256(data).hexdigest()!=PIN['working.sch'] or sha256(copper).hexdigest()!=PIN['working.brd']:
        raise ValueError('Unreviewed ACS72X inputs')
    src = ET.fromstring(data)
    wires = src.findall('.//net/segment/wire')
    if (src.find(".//layer[@number='91']") is not None or data.count(b'</layers>')!=1
            or len(wires)!=19 or any(w.get('layer')!='91' for w in wires)):
        raise ValueError('Unexpected Eagle net layer')
    sheet.write_bytes(data.replace(b'</layers>',
        b'<layer number="91" name="Nets" color="2" fill="1" visible="yes" active="yes"/>\n</layers>'))
    groups = {}
    for signal in ET.fromstring(copper).findall('.//board/signals/signal'):
        contacts = [(REFS.get(c.get('element'),c.get('element')),c.get('pad')) for c in signal.findall('contactref')]
        if contacts:
            groups[signal.get('name')]=sorted(contacts)
    if len(groups)!=6 or sum(map(len,groups.values()))!=19:
        raise ValueError('Unexpected original copper contacts')
    return groups


def verify(cli, folder, expected):
    sheet = folder/'working.kicad_sch'
    if (len(list(sx.children(sx.parse(sheet.read_text('utf8')),'wire')))!=19
            or export(cli,sheet)!=expected):
        raise ValueError('Imported wire count or pin groups disagree with reviewed ACS72X sources')

