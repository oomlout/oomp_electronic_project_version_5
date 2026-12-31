"""Reconcile printed reference labels only through explicit legacy sheet paths."""
from collections import Counter
from pathlib import Path
import csv
import json
import re

from kicad_agents import kicad_sexpr as sx


COMPONENT = re.compile(r'(?ms)^\$Comp\r?\n(.*?)^\$EndComp(?=\r?$)')
HEADER = re.compile(r'L \S+ (\S+)\r?\nU \d+ 1 ([0-9a-fA-F]{8})\r?\n')
FIELD = re.compile(r'(?m)^F ([012]) "([^"\r\n]*)" ')
LABEL = re.compile(r'[a-zA-Z0-9_+./-]{1,60}')


def applies(name, records):
    with Path(__file__).with_name('reference_sources.tsv').open(encoding='utf8') as stream:
        return any(row['board'] == name and row['pcb_sha256'] == records['working.kicad_pcb']
                   and row['sheet_sha256'] == records['working.sch']
                   for row in csv.DictReader(stream, delimiter='\t'))


def plan(sheet, pcb):
    """The board reference may be the legend, e.g. BMP280 instead of U2."""
    stamps = {}
    used = Counter()
    for block in COMPONENT.finditer(sheet):
        m = HEADER.match(block[1])
        if not m:
            return []
        ref, stamp = m.groups()
        if stamp in stamps:
            return []
        fields = FIELD.findall(block[1])
        if len(fields) != 3 or dict(fields).get('0') != ref:
            return []
        stamps[stamp] = ref, dict(fields)
        used[ref] += 1
    # Avoid parsing every PCB when all labels are already schematic references.
    labels = re.findall(r'\(fp_text reference ("[^"]*"|\S+) ', pcb)
    if not any(s.strip('"') not in used and LABEL.fullmatch(s.strip('"')) for s in labels):
        return []
    tree = sx.parse(pcb)
    labels = Counter()
    paths = Counter()
    candidates = []
    for module in sx.children(tree, 'module'):
        texts = [x for x in sx.children(module,'fp_text') if x[1] in ('reference','value')]
        if len(texts) != 2 or len({x[1] for x in texts}) != 2:
            return []
        fields = {x[1]:x[2] for x in texts}
        label = fields['reference']
        labels[label] += 1
        links = sx.children(module,'path')
        if len(links) != 1 or len(links[0]) != 2 or not links[0][1].startswith('/'):
            continue
        stamp = links[0][1][1:]
        paths[stamp] += 1
        if stamp not in stamps or label in used or not LABEL.fullmatch(label):
            continue
        old, symbol = stamps[stamp]
        if (not LABEL.fullmatch(old) or used[old] != 1 or not symbol.get('1') or
                fields['value'] != symbol['1'] or module[1] != symbol.get('2') or
                not any(sx.child(p, 'net') for p in sx.children(module, 'pad'))):
            continue
        candidates.append(dict(stamp=stamp, schematic=old, board=str(label),
                               value=symbol['1'], footprint=symbol['2']))
    return [x for x in candidates if paths[x['stamp']] == labels[x['board']] == 1
            and not labels[x['schematic']]]


def align(sheet, aliases):
    changes = {a['stamp']:a for a in aliases}
    def rewrite(m):
        body = m[1]
        header = HEADER.match(body)
        a = changes.pop(header[2], None)
        if not a:
            return m[0]
        ref = next(x for x in FIELD.finditer(body) if x[1]=='0')
        if header[1] != a['schematic'] or ref[2] != header[1]:
            raise ValueError('Legacy annotation changed')
        return (sheet[m.start():m.start(1)] + body[:header.start(1)] + a['board'] +
                body[header.end(1):ref.start(2)] + a['board'] + body[ref.end(2):] +
                sheet[m.end(1):m.end()])
    text = COMPONENT.sub(rewrite, sheet)
    if changes:
        raise ValueError('Missing reference path')
    return text


def upgrade(convert, folder, cli, source, *, recovery=None):
    if recovery:
        raise ValueError('Recovered symbol identities need separate review')
    if folder.name != 'original_converted' or folder.parent.name != 'publish':
        raise ValueError('Expected unpublished sheet')
    sheet = folder/'working.sch'
    raw = sheet.read_bytes()
    text = raw.decode('utf8')
    aliases = plan(text, source.read_text('utf-8-sig'))
    if not aliases:
        raise ValueError('Legacy reference evidence changed')
    try:
        sheet.write_bytes(align(text, aliases).encode('utf8'))
        # The normal export must still agree on every connected pin group.
        record = convert(folder, cli, source)
    finally:
        sheet.write_bytes(raw)
    record['reference_aliases'] = aliases
    (folder/'legacy_sheet.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf8')
    return record
