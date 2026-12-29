"""Preserve unusable library indexes as evidence for self-contained native KiCad sources."""
from pathlib import PurePosixPath as P
from kicad_agents import kicad_sexpr as sx


def inspect(pcb,sheets,tables):
    layout=sx.parse(pcb.decode('utf-8-sig'))
    if layout[0]!='kicad_pcb' or sx.children(layout,'module'):
        raise ValueError('Native self-contained layout required')
    placed=sx.children(layout,'footprint')
    if not placed or not any(sx.children(f,'pad') for f in placed):
        raise ValueError('No embedded electrical footprints')
    for footprint in placed:
        if not any(isinstance(entry,list) and entry[0] in ('pad','fp_line','fp_poly','fp_rect','fp_arc','fp_circle','fp_curve')
                   for entry in footprint):
            raise ValueError('Missing embedded footprint geometry')
    count=0
    for sheet in sheets:
        root=sx.parse(sheet.decode('utf-8-sig'))
        banks=sx.children(root,'lib_symbols')
        if root[0]!='kicad_sch' or len(banks)!=1:raise ValueError('Missing embedded symbol bank')
        entries=sx.children(banks[0],'symbol')
        cache={e[1]:e for e in entries}
        if len(cache)!=len(entries):raise ValueError('Duplicate embedded symbol')
        for instance in sx.children(root,'symbol'):
            keys=sx.children(instance,'lib_id')
            local=sx.children(instance,'lib_name')
            if len(keys)!=1 or len(local)>1:raise ValueError('Ambiguous native symbol')
            name=(local or keys)[0][1]
            if name not in cache or sx.children(cache[name],'extends') or not sx.children(cache[name],'symbol'):
                raise ValueError('Missing embedded definition '+name)
            count+=1
    if not count:raise ValueError('No symbol instances')
    for name,table in tables.items():
        root=sx.parse(table.decode('utf-8-sig'))
        if P(name).name not in ('fp-lib-table','sym-lib-table') or root[0]!=P(name).name.replace('-','_'):
            raise ValueError('Invalid native table')
        for lib in sx.children(root,'lib'):
            if len(sx.children(lib,'uri'))!=1:raise ValueError('Ambiguous library URI')
    return dict(tables=sorted(tables),footprints=len(placed),symbols=count,sheets=len(sheets),
                basis='Embedded KiCad definitions. Upstream library tables archived as text for reference only.')

