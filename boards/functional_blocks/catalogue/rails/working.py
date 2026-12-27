"""Trace named supplies and control points without interpreting voltage, ratings or fitted options."""
from collections import defaultdict
import re
from ..ledger.working import check
from ..intake.working import connected


def label(name):
    s=str(name or '').upper().split('/')[-1].replace('~{','').replace('}','')
    for kind,pattern in (
        ('return',r'(?:[PAD]?GND|VSS|0V)'),
        ('supply',r'(?:VCC(?:A|B|IO)?|V_IN|VIN\d*|VOUT\d*|VBUS\d*|V_?USB(?:_\d+)?|VDD(?:IO|A|_OUT|\d*)|V_?BATT?\d*|V_SYS|VSYS|RAW|CELL|SYSOUT|V[+-]|VNEG|VPOS|BATT(?:[+-]|-INPUT)?|BATTERY_IN|VIO|VAUX|VLIPO|V_PU|RTC_3V|VREG_\dV\d|[+-]?[0-9]+(?:\.[0-9]+)?V[0-9]*(?:_P)?)'),
        ('reference_or_sense',r'VBATSENS|VREF|VCUTOFF|VBUS_VS_DISCH|VOS'),
        ('control',r'VREG_EN|VSEL|VBUS_EN_SNK'),
        ('feedback',r'FB[12PN]?|VSENSE|ISENSE|SENSE[+-]?|VFB'),
        ('switch_node',r'BSW|SW[12]?|LX[12]?|BST'),
        ('control',r'EN[12PN]?|ENABLE|SHDN|PGOOD|STAT[12]?|THERM|PROG|LBO|LBI|CE|CHG|PG|ILIM|ISET|VSET')):
        if re.fullmatch(pattern,s):
            return kind


def trace(d):
    by_net=defaultdict(list)
    labels=defaultdict(set)
    for ref,c in d['components'].items():
        for p in c['pins']:
            n=p['net']
            if not connected(n):
                continue
            point=dict(ref=ref,number=p['pin'],name=p['name'],unit=p['unit'],leaf=p['leaf'])
            by_net[n].append(point)
            if n in ('+','-'):
                labels[n].add('polarity')
            for s in (n,p['name']):
                kind=label(s)
                if kind:
                    labels[n].add(kind)
    result={}
    for n,kinds in sorted(labels.items()):
        alias=d['routing']['aliases'].get(n,n)
        route=d['routing']['routes'].get(alias)
        result[n]=dict(tags=sorted(kinds),pcb_net=alias,pins=by_net[n],
                       segments_mm=route['length_mm'] if route else None)
    empty={n:r for n,r in d['routing']['routes'].items()
           if not r['terminals'] and (r['segments'] or r['vias'] or r['zones'])}
    return dict(scope='CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.',
                named=result,copper_without_contacts=empty)


def markdown(report):
    names=report['named']
    lines=['<details>','<summary>Supply and control connections</summary>','',report['scope'],'',
           '| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |','|---|---|---:|---|---:|']
    for n,item in names.items():
        blocks=list(dict.fromkeys(p['leaf'].split('/')[0] for p in item['pins']))
        mm=item['segments_mm']
        text='unknown' if mm is None else f'{mm:.2f}'
        lines.append('| '+' | '.join(['`'+n.replace('|','&#124;')+'`',', '.join(item['tags']),str(len(item['pins'])),
                                     ', '.join(blocks),text])+' |')
    lines.append('')
    if report['copper_without_contacts']:
        lines+=['Copper groups without assigned contact pairs are listed separately in the analysis.','']
    lines+=['Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.','',
            'See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.','','</details>']
    return '\n'.join(lines) if names else ''
