"""Read-only screening of every published project. A hit is a lead for inspection."""
import csv
import io
import json
import re
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

from ..common.working import CONFIG, REPORT, ROOT, catalog, read, save


def inspect(board, patterns):
    key = board['id']
    path = ROOT/'parts'/key/'oomp_normalized'
    route = json.loads((path/'mcp_assets/routing.json').read_bytes())
    if route['board_id'] != key:
        raise ValueError(key)
    summary = route['summary']
    rows = list(csv.DictReader(io.StringIO((path/'presentation/bom.csv').read_text(encoding='utf-8-sig'))))
    sch = path/'mcp_assets/schematic/netlist.json'
    circuit = json.loads(sch.read_bytes()) if sch.exists() else {}
    if circuit and circuit['board_id'] != key:
        raise ValueError(key)
    symbols = circuit.get('symbols', [])
    terms = '\n'.join(' '.join(r.get(k) or '' for k in ('value','footprint','oomp_id','symbol'))
                      for r in rows + symbols)
    hints = {tag for tag, pattern in patterns.items() if pattern.search(terms)}
    nets = defaultdict(set)
    caps = defaultdict(list)
    pairs = []
    for s in symbols:
        ref = s['reference']
        pins = [p['net'] for p in s['pins'] if p['net'] and not p['net'].startswith('unconnected-')]
        for n in pins:
            nets[n].add(ref)
        if len(pins) == 2 and re.fullmatch('C[0-9]+',ref) and 'GND' in pins:
            for rail in set(pins)-{'GND'}:
                caps[rail].append(s['value'])
        pin = {p.get('name'):p['net'] for p in s['pins']}
        vin, vout = pin.get('IN') or pin.get('VIN'), pin.get('OUT') or pin.get('VOUT')
        if vin and vout and vin != vout and pin.get('EN') == vin and pin.get('GND') == 'GND':
            pairs.append((ref,vin,vout))
    motifs = set()
    for ref,vin,vout in pairs:
        motifs.add('enable_tied_to_input')
        if caps[vin] and caps[vout]:
            motifs.add('grounded_caps_both_rails')
    if any(len(w)==2 and any(re.fullmatch('R[0-9]+',x) for x in w) and
           any(re.fullmatch('(D|LED)[0-9]+',x) for x in w) for w in nets.values()):
        motifs.add('resistor_diode_pair')
    if any(len(v)>=2 for v in caps.values()):
        motifs.add('parallel_grounded_caps')
    return dict(id=key, short=board['short'], owner=board['owner'], bom=len(rows),
                schematic=bool(circuit), symbols=len(symbols), width_mm=board['width_mm'],
                height_mm=board['height_mm'], layers=summary.get('layer_count'), vias=summary.get('vias'),
                tracks=summary.get('tracks'), trace_mm=summary.get('trace_length_mm'),
                candidates=' '.join(sorted(hints)), motifs=' '.join(sorted(motifs)),
                tied_en_refs=' '.join(r for r,_,_ in pairs))


def main():
    patterns = {group+'_'+sub:re.compile(rx,re.I) for group,entries in read(CONFIG/'taxonomy.yaml').items()
                for sub,rx in entries.items() if rx}
    boards = catalog()
    with ThreadPoolExecutor(max_workers=4) as pool:
        rows = list(pool.map(lambda b:inspect(b,patterns),boards))
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    save(REPORT/'survey.csv',stream.getvalue())
    stats = dict(projects=len(rows), physical_rows=sum(r['bom'] for r in rows),
                 netlists=sum(r['schematic'] for r in rows), outlines=sum(bool(r['width_mm'] and r['height_mm']) for r in rows),
                 routing_reports=len(rows), tracks=sum(r['tracks'] or 0 for r in rows), vias=sum(r['vias'] or 0 for r in rows))
    for kind in ('motifs','candidates'):
        stats[kind] = dict(Counter(tag for row in rows for tag in row[kind].split()).most_common())
    save(REPORT/'survey.yaml',stats)
    print(stats)


if __name__=='__main__':
    main()
