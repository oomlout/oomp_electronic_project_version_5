"""Staging translations for legacy sheet records with unambiguous modern forms."""
from collections import Counter
import json
import re

BITMAP = re.compile(rb'(?m)^(\$Bitmap\r?\nPos -?\d+ -?\d+\r?\nScale \d+),(\d{6})(?=\r?\nData\r?$)')
REVISION = re.compile(rb'(?m)^Rev("v\d+\.\d+")(?=\r?\nComp )')
BUS = re.compile(rb'(?m)^Entry Bus Bus(?=\r?\n[ \t]+-?\d+[ \t]+-?\d+[ \t]+-?\d+[ \t]+-?\d+[ \t]*\r?$)')
HIDDEN = re.compile(rb'(?m)^L (?!power:)([^ \r\n]+) (#G|#LOGO|#PWR)\?(?=\r?$)')
ALIAS = re.compile(rb'(?m)^L \+3,3V (#PWR\d+)(?=\r?$)')
BLOCK = re.compile(rb'(?ms)^\$Comp\r?\n(.*?)^\$EndComp(?=\r?$)')


def applies(data):
    return any(p.search(data) for p in (BITMAP, REVISION, BUS, HIDDEN, ALIAS))


def normalize(data, cache):
    changes = Counter()
    data, changes['bitmap_scale'] = BITMAP.subn(rb'\1.\2', data)
    data, changes['revision'] = REVISION.subn(rb'Rev \1', data)
    # A legacy bus-to-bus entry is a diagonal bus segment, not a single-wire entry.
    data, changes['bus_segments'] = BUS.subn(b'Wire Bus Line', data)
    if HIDDEN.search(data) or ALIAS.search(data):
        defs = {}
        for d in re.findall(rb'(?ms)^DEF (.*?)^ENDDEF\r?$', cache):
            defs.setdefault(d.split()[0], []).append(d)
        def translate(block):
            body = block[1]
            m = HIDDEN.match(body)
            if m:
                name, ref = m.groups()
                options = defs.get(name.replace(b':', b'_'), [])
                if len(options) != 1:
                    return block[0]
                definition = options[0]
                header = definition.splitlines()[0].split()
                pins = re.findall(rb'(?m)^X .+$', definition)
                if (header[1] != ref or not re.search(rb'(?m)^F 2 "" ',body) or
                        body.count(b'F 0 "'+ref+b'?" ') != 1):
                    return block[0]
                if ref in (b'#G',b'#LOGO'):
                    if pins or b'LOGO_' not in name.upper():
                        return block[0]
                elif header[-1] != b'P' or len(pins) != 1 or pins[0].split()[-2:] != [b'W', b'N']:
                    return block[0]
                # An internal symbol reference must not identify a physical component.
                updated = ref + str(7000000 + block.start()).encode()
                if updated in data:
                    raise ValueError('Duplicate internal annotation')
                changes['internal_references'] += 1
                return block[0].replace(b' '+ref+b'?', b' '+updated, 1).replace(
                    b'F 0 "'+ref+b'?" ',b'F 0 "'+updated+b'" ',1)
            m = ALIAS.match(body)
            if m:
                parent = defs.get(b'+3.3V', [])
                if len(parent) != 1 or b'+3,3V' in defs:
                    return block[0]
                definition = parent[0]
                if (definition.splitlines()[0].split()[1:] != b'#PWR 0 0 Y Y 1 F P'.split()
                        or b'ALIAS +3,3V' not in definition.splitlines()
                        or [s.split() for s in definition.splitlines() if s.startswith(b'X ')] !=
                           [b'X +3.3V 1 0 0 0 U 30 30 0 0 W N'.split()]
                        or body.count(b'F 1 "+3,3V" ') != 1):
                    return block[0]
                changes['cached_voltage_alias'] += 1
                return block[0].replace(b'L +3,3V ', b'L +3.3V ',1).replace(b'F 1 "+3,3V" ',b'F 1 "+3.3V" ',1)
            return block[0]
        data = BLOCK.sub(translate, data)
    return data, +changes


def upgrade(convert, folder, cli, source):
    if folder.name != 'original_converted' or folder.parent.name != 'publish':
        raise ValueError('Expected unpublished sheet')
    sheet = folder/'working.sch'
    raw = sheet.read_bytes()
    staged, changes = normalize(raw, (folder/'working-cache.lib').read_bytes())
    if not changes:
        raise ValueError('No supported legacy syntax change')
    try:
        sheet.write_bytes(staged)
        result = convert(folder,cli,source)
    finally:
        sheet.write_bytes(raw)
    result['legacy_syntax'] = changes
    (folder/'legacy_sheet.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    return result
