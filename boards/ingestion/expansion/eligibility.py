"""Identify empty projects cheaply. Keep the original pin and reason for every hold."""
import re
from boards.definitions.working import read
from boards.ingestion.sources.working import verify
from kicad_agents import kicad_sexpr as sx


def repeated_legacy_refs(board,schematic):
    """Do not merge separate copper instances into one cache symbol."""
    from collections import Counter
    symbols=Counter(m.group(1) for m in re.finditer(r'(?m)^L \S+ ([^\s#]+)\s*$',schematic))
    refs=Counter()
    for item in sx.children(board,'module')+sx.children(board,'footprint'):
        if not any(sx.children(pad,'net') for pad in sx.children(item,'pad')):continue
        fields=sx.children(item,'fp_text')+sx.children(item,'property')
        ref=next((a[2] for a in fields if len(a)>2 and a[1].lower()=='reference'),None)
        if ref in symbols:refs[ref]+=1
    return {r:qty for r,qty in refs.items() if qty>1 and symbols[r]==1}


def footprint_example(layout,readmes):
    if not any(re.search(r'(?im)^#\s+(?:KiCad\s+)?Symbol and Footprint for\s+\S',s) for s in readmes):
        return False
    board=sx.parse(layout.decode('utf-8-sig'))
    sites=sx.children(board,'footprint')+sx.children(board,'module')
    if len(sites)!=1 or any(sx.children(board,key) for key in ('segment','arc','zone','via')):
        return False
    if any(isinstance(o,list) and o[0].startswith('gr_') and 'Edge.Cuts' in str(o) for o in board):
        return False
    nets=[n[-1] for pad in sx.children(sites[0],'pad') for n in sx.children(pad,'net')]
    return all(n.startswith('unconnected-(') for n in nets)


def missing_outline(layout):
    """A layer definition is not an edge. Check board and footprint primitives."""
    board=sx.parse(layout.decode('utf-8-sig'))
    for parent in [board,*sx.children(board,'footprint'),*sx.children(board,'module')]:
        for drawing in parent:
            if not isinstance(drawing,list) or not drawing or not drawing[0].startswith(('gr_','fp_')):continue
            if any(layer[1]=='Edge.Cuts' for layer in sx.children(drawing,'layer') if len(layer)>1):
                return False
    return True


def hold_reason(root,v):
    board=root/'config/part_details'/v['proposed_id']
    source=board/'original'
    manifest=read(source/'source_manifest.yaml')
    meta=read(board/'working.yaml')
    if manifest['upstream_commit']!=v['revision_sha'] or meta.get('catalogue_expansion',{}).get('key')!=v['key']:
        raise ValueError('Input identity mismatch')
    verify(source,manifest)
    if manifest['format']!='kicad':return
    layout=(source/'working.kicad_pcb').read_bytes()
    if not re.search(rb'\((?:footprint|module)\s',layout):
        return 'No PCB footprints. Review empty layout or deliberately bare board.'
    if re.search(rb'\((?:segment|arc|via)\s',layout) and re.search(rb'\(net\s+[1-9]\d*\)',layout):
        if not re.search(rb'\(net\s+[1-9]\d*\s+"',layout):
            root=sx.parse(layout.decode('utf-8-sig'))
            ids={n[1] for n in sx.children(root,'net') if len(n)>2}
            routes=[r for kind in ('segment','arc','via') for r in sx.children(root,kind)]
            missing={n[1] for r in routes for n in sx.children(r,'net')
                     if n[1].isdecimal() and n[1]!='0' and n[1] not in ids}
            if missing and not ids:
                return 'Numbered traces have no PCB net definitions. Review source nets '+', '.join(sorted(missing)[:12])
    if not re.search(rb'\((?:segment|via)\s',layout) and footprint_example(layout,
          (p.read_text('utf-8-sig',errors='replace') for p in (source/'upstream').glob('*README*'))):
        return 'Symbol and footprint example per upstream README. One isolated component without board outline or routing.'
    if layout.count(b'Edge.Cuts')<=1 and missing_outline(layout):
        return 'No Edge.Cuts drawing in the source PCB or footprints. Interactive BOM needs a supplied outline.'
    if manifest.get('legacy_sheet'):
        repeated=repeated_legacy_refs(sx.parse(layout.decode('utf-8-sig')),(source/'working.sch').read_text('utf-8-sig'))
        if repeated:
            return 'Repeated connected footprints for single legacy schematic references. Inspect panelization: '+str(repeated)[:310]
        return
    sheet=(source/'working.kicad_sch').read_bytes()
    if not re.search(rb'\((?:symbol|sheet)\s',sheet):
        if b'visually appealing 3D model' in sheet:
            return 'Upstream describes this as a visual 3D model. No circuit symbols.'
        return 'Empty schematic. Inspect mechanical purpose and alternate source sheets.'

