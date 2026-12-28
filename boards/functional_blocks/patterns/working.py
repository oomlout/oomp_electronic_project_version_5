"""Publish board patterns from verified examples. No new circuit partitions."""
import json
import re
from mcp_server.schematic.export.working import fingerprint, inputs
from ..analysis.working import check
from ..common.working import ROOT, CONFIG, LIB, read, catalog, digest


def evidence(board, example):
    project=board['id']
    config=ROOT/'config/part_details'/project
    read(config/'working.yaml')
    for f in read(config/'original/source_manifest.yaml')['files']:
        check(digest(config/'original'/f['path'])==f['sha256'],project)
    base=ROOT/'parts'/project/'oomp_normalized'
    sheet=base/'mcp_assets/schematic'
    data=json.loads((sheet/'netlist.json').read_bytes())
    check(data['board_id']==project and data['source_sha256']==fingerprint(*inputs(base)),project)
    symbols={s['reference']:s for s in data['symbols']}
    for ref,value in example['components'].items():
        check(symbols[ref]['value']==value,(project,ref))
    for net,refs in example['connections'].items():
        for ref in refs:
            check(net in {p['net'] for p in symbols[ref]['pins']},(project,net,ref))
    drawing=base/'presentation/images/dimensions_a4.png'
    check(drawing.is_file() and (sheet/'sheets.pdf').is_file(),project)
    analysis=base/'analysis/functional_blocks.yaml'
    # This index describes the frozen excerpts. Later catalogue partitions
    # have a separate registry and are checked against it at their checkpoint.
    document=read(analysis) if analysis.exists() else {}
    if document.get('schema')==2:
        check(document['project_id']==project and document['pattern_path'][:2]==['board_pattern','mcu_breakout']
              and example['board']=='59779d','unexpected catalogue excerpt')
        check(document['evidence']['schematic_sha256']==data['source_sha256'],'excerpt evidence changed')
        document={}
    return dict(**example,project_id=project,source_sha256=data['source_sha256'],
                drawing=drawing.relative_to(ROOT).as_posix(),schematic=(sheet/'sheets.pdf').relative_to(ROOT).as_posix(),
                blocks=[b['part_id'] for b in document.get('blocks',[])])


def records():
    boards={b['short']:b for b in catalog()}
    modules=set(read(LIB/'index.yaml')['parts'])
    table={}
    for spec in read(CONFIG/'board_patterns.yaml'):
        path=spec['path']
        check(path[0]=='board_pattern' and all(re.fullmatch('[a-z0-9_]+',p) for p in path),path)
        key='_'.join(path)
        check(key not in table,key)
        parent=table['_'.join(path[:-1])] if len(path)>1 else {}
        row=dict(id=key,name_readable=spec['title'],kind='board_pattern',
                 parent_id=parent.get('id'),description=spec['description'],
                 **{f'taxonomy_{i}':v for i,v in enumerate(path,1)},
                 children=[],examples=[],ideal=None)
        for field in ('interface','vendor'):
            if field in spec or field in parent:
                row[field]=spec.get(field,parent.get(field))
        for field in ('required','optional'):
            row[field]=parent.get(field,[])+spec.get(field,[])
            check(set(row[field])<=modules,key)
        if parent:
            parent['children'].append(key)
        table[key]=row
        for example in spec.get('examples',[]):
            board=boards[example['board']]
            check(not example.get('vendor') or example['vendor']==board['owner'].lower(),key)
            ex=evidence(board,example)
            check(set(ex['blocks'])<=modules,key)
            for n in range(1,len(path)+1):
                table['_'.join(path[:n])]['examples'].append(ex)
    return table


def publish(write=True):
    from ..pattern_examples.working import publish as publish_examples
    publish_examples(records(),verify=not write)


if __name__=='__main__':
    publish()
