"""Preserve legacy sheet dimensions using KiCad's custom paper setting."""
from decimal import Decimal
import hashlib
import json
import re

from kicad_agents import kicad_sexpr as sx

HEADER = re.compile(rb'(?m)^\$Descr (A|B|C|USLedger|A3) (\d+) (\d+)( portrait)?(?=\r?$)')
SIZES = {(b'A', 11000, 8500), (b'B', 17000, 11000), (b'C', 22000, 17000),
         (b'USLedger', 17000, 11000), (b'A3', 16535, 11693)}


def layout(raw):
    headers = list(HEADER.finditer(raw))
    if len(headers) != 1:
        return None
    item = headers[0]
    name, width, height, portrait = item.groups()
    width, height = int(width), int(height)
    if name == b'A3' and not portrait:
        return None
    size = (name, height, width) if portrait else (name, width, height)
    if size in SIZES:
        return item.group().decode('ascii'), width, height


def upgrade(convert, folder, *args, **kwargs):
    if folder.name != 'original_converted' or folder.parent.name != 'publish':
        raise ValueError('Expected unpublished sheet')
    sheet = folder/'working.sch'
    raw = sheet.read_bytes()
    header, w, h = layout(raw)
    try:
        sheet.write_bytes(HEADER.sub(f'$Descr User {w} {h}'.encode(), raw))
        record = convert(folder, *args, **kwargs)
    finally:
        sheet.write_bytes(raw)
    result = sx.parse((folder/'working.kicad_sch').read_text('utf8'))
    paper = sx.child(result, 'paper')
    if not paper or paper[1] != 'User' or list(map(Decimal, paper[2:])) != [
            Decimal(x)*Decimal('0.0254') for x in (w, h)]:
        raise ValueError('Sheet dimensions changed')
    record['paper'] = dict(original=header, converted=paper[1:],
                           source_sha256=hashlib.sha256(raw).hexdigest())
    (folder/'legacy_sheet.json').write_text(json.dumps(record, indent=2)+'\n', encoding='utf8')
    return record
