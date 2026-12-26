"""Materialize a standalone OOMP taxonomy, circuit and layout records with reverse lookup."""
from collections import defaultdict

from ..common.working import CONFIG, LIB, ROOT, save, read
from ..analysis.working import check
from ..categories.working import category


def build(results,write=True):
    records, index = {}, []
    names = defaultdict(list)
    sources=read(CONFIG/'design_numbers.yaml')
    families={}
    ordered=sorted(results,key=lambda result:list(sources).index(result[0]['short']))

    def register(path, kind, occurrence=None):
        pid = '_'.join(path)
        item = records.setdefault(pid,dict(id=pid, name_readable=' / '.join(n.replace('_',' ') for n in path[1:]),
            **(category('/'.join(path[1:])) if len(path)>1 else {}),
            kind=kind, parent_id='_'.join(path[:-1]) if len(path)>1 else None,
            **{f'taxonomy_{i}':n for i,n in enumerate(path,1)}, children=[], occurrences=[]))
        check(item['kind']==kind, f'conflicting levels {pid}')
        if occurrence:
            item['occurrences'].append(occurrence.copy())
        return item

    root = ['functional_block']
    register(root,'root')
    for family,types in read(CONFIG/'taxonomy.yaml').items():
        register(root+[family],'function')
        for typ in types:
            register(root+[family,typ],'topology')
    for data,base,*_ in ordered:
        source=sources[data['short']]
        data['source_label']=source['name']
        for block in data['blocks']:
            path = block['design_path']
            ref = dict(project_id=data['project_id'], block=block['id'],
                       analysis=(base/'analysis/functional_blocks.yaml').relative_to(ROOT).as_posix())
            for i in range(1,len(path)+1):
                kind = {1:'root',2:'function',3:'topology',len(path)-1:'designer',len(path):'family'}.get(i,'specification')
                node = register(path[:i],kind,ref)
            node['era'] = data['era']
            node['designer'] = data['owner']
            block['family_id'] = node['id']
            sig = block['signatures']
            identity=(node['id'],sig['resistor_symmetric'])
            source_name=families.setdefault(identity,source['name'])
            design = register(path+[source_name],'design',ref)
            check(design.get('resistor_symmetric_key',identity[1])==identity[1], 'Source needs a second design suffix')
            design.update(source_name=source_name, role_values=block['role_values'].copy(),
                          component_selection=sig['selection'],resistor_symmetric_key=identity[1])
            layouts=design.setdefault('layouts',[])
            layout=next((v for v in layouts if v['placement_key']==sig['placement']),None)
            if not layout:
                layout=dict(name=f'layout_{len(layouts)+1:03}',placement_key=sig['placement'],examples=[])
                layouts.append(layout)
            layout['examples'].append(dict(project=data['short'],source_name=source['name'],
                evidence=source['evidence'],block=block['id'],topology_key=sig['topology'],circuit_key=sig['circuit'],
                terminals={k:list(v) for k,v in block['terminals'].items()}))
            if 'routing' in data:
                layout['examples'][-1]['source_selection']=[
                    dict(ref=ref,footprint=data['components'][ref]['footprint'],
                         value=data['components'][ref]['value'],oomp_id=data['components'][ref]['oomp_id'])
                    for ref in [block['primary'],*block['supporting']]]
            block.update(**category(block['category_path']),part_id=design['id'],design_id=design['id'],design_name=source_name,layout=layout['name'])
            block['occurrence_id']=data['project_id']+'#'+block['id']
            index.append(dict(short=data['short'],block=block['id'],title=block['label'],part=design['id'],
                              name=source_name,layout=block['layout'],
                              **sig,project_id=data['project_id']))
            names[block['category_path']].append(data['short']+' '+block['id'])
    from ..navigation.working import representatives
    representatives(results,records)
    for pid,item in records.items():
        if item['parent_id']:
            records[item['parent_id']]['children'].append(pid)
    for pid,item in records.items():
        item['children'].sort()
        item['board_count']=len({r['project_id'] for r in item['occurrences']})
        if write:
            save(LIB/pid/'working.yaml',item)
    if not write:
        check(read(LIB/'index.yaml')==dict(parts=sorted(records),instances=index),'part index')
        return records
    save(LIB/'index.yaml',dict(parts=sorted(records),instances=index))
    lines=['# Functional block parts','',
        'Five pilot projects and five sensor breakouts. Open any used part to browse its parent, designer, circuit, layout and exact project references.',
        '', '[Browse illustrated modules](../navigation/functional_block/README.md) · [All records](index.yaml) · [Build guide](../boards/functional_blocks/README.md) · [Comparison sheets](../report/functional_blocks/README.md)',
        '', '| Functional path | Board and block |','|---|---|']
    for name,hits in sorted(names.items()):
        pid='functional_block_'+name.replace('/','_')
        lines.append(f'| [{name}]({pid}/working.yaml) | {", ".join(hits)} |')
    save(LIB/'README.md','\n'.join(lines)+'\n')
    return records
