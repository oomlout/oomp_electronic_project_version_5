"""Expand KiCad's equal-axis drill shorthand in the converted copy only."""
import re
from kicad_agents import kicad_sexpr as sx

SHORT=re.compile(rb'(\(drill\s+oval\s+)([0-9]+(?:\.[0-9]+)?)(?=\s*(?:\)|\(offset\b))')


def expanded(raw):
    root=sx.parse(raw.decode('utf-8-sig'))
    count=0
    for fp in sx.children(root,'footprint'):
        for pad in sx.children(fp,'pad'):
            drill=sx.child(pad,'drill')
            if not drill or drill[1]!='oval':continue
            if len(drill)==3 or len(drill)==4 and isinstance(drill[3],list) and drill[3][0]=='offset':
                if isinstance(drill[2],list) or float(drill[2])<=0:raise ValueError('Invalid oval dimension')
                drill.insert(3,drill[2])
                count+=1
    data,n=SHORT.subn(rb'\1\2 \2',raw)
    if n!=count or sx.parse(data.decode('utf-8-sig'))!=root:
        raise ValueError('Unverified drill shorthand outside footprint pads')
    return data

