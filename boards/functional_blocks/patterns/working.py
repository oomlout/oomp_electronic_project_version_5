"""Publish board patterns from verified examples. No new circuit partitions."""
import json
import re
import yaml
from mcp_server.schematic.export.working import fingerprint, inputs
from ..analysis.working import check
from ..common.working import ROOT, CONFIG, LIB, read, save, catalog, digest
from ..categories.working import levels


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
            check(not row.get('vendor') or row['vendor']==board['owner'].lower(),key)
            ex=evidence(board,example)
            check(set(ex['blocks'])<=modules,key)
            for n in range(1,len(path)+1):
                table['_'.join(path[:n])]['examples'].append(ex)
    return table


def publish(write=True):
    from ..navigation.working import taxonomy, url
    table=records()

    def output(file,body):
        if file.suffix=='.md':
            start,end='<!-- board-pattern:start -->','<!-- board-pattern:end -->'
            old=file.read_text(encoding='utf8') if file.exists() else ''
            if file.is_relative_to(ROOT/'navigation') and old.rstrip().endswith('Generated from the populated OOMP taxonomy by Roboclick and Jinja.'):
                old=''
            text=start+'\n'+body.rstrip()+'\n'+end
            if start in old:
                check(old.count(start)==old.count(end)==1,file)
                # The square generator owns its own section below the pattern heading.
                section=old.split(start,1)[1].split(end,1)[0]
                square_start,square_end='<!-- square:start -->','<!-- square:end -->'
                if square_start in section or square_end in section:
                    check(section.count(square_start)==section.count(square_end)==1,file)
                    prefix,rest=section.split(square_start)
                    fragment,after=rest.split(square_end)
                    check(len(prefix.strip().splitlines())==1 and after.startswith('\n\n'),file)
                    heading,contents=text.split('\n\n',1)
                    text=heading+'\n\n'+square_start+fragment+square_end+'\n'*(len(after)-len(after.lstrip('\n')))+contents
                body=old.split(start)[0]+text+old.split(end)[1]
            else:
                body=(old.rstrip()+'\n\n' if old else '')+text+'\n'
        if write:
            save(file,body)
        else:
            check(file.read_text(encoding='utf8')==body,file)

    for key,row in table.items():
        dest=ROOT/'parts'/key
        path=taxonomy(row)
        nav=ROOT/'navigation'/('/'.join(path))/'README.md'
        yamlfile=dest/'working.yaml'
        if yamlfile.exists():
            old=read(yamlfile)
            check(old.get('id')==key and old.get('kind')=='board_pattern',key)
        output(yamlfile,yaml.dump(row,Dumper=yaml.CSafeDumper,sort_keys=False,allow_unicode=True))
        output(dest/'README_AI.md',f"""# {row['name_readable']}

[{key}](working.yaml) inherits its parent’s roles. The examples include descendants. Verify the listed nets and component values against the source schematic before reuse. An empty blocks list means the board has no published partition.

Edit [board_patterns.yaml](../../config/functional_blocks/board_patterns.yaml) and run `python -m boards.functional_blocks.patterns.working`. Keep the reviewed ideal empty until approval.
""")
        for file in (dest/'README.md',nav):
            def link(p):
                return url(file,p)
            lines=['# '+row['name_readable'],'',r'\_'.join(f'[{n}]({u})' for n,u in levels(path)),'',row['description'],'']
            if file==nav:
                lines+=['[Up one level](../README.md) · [Part record]('+link(dest/'README.md')+')','']
            else:
                lines+=['[Navigation]('+link(nav)+') · [YAML](working.yaml) · [AI notes](README_AI.md)','']
            if row['children']:
                lines+=[' · '.join(f"[{table[k]['name_readable']}]({link(ROOT/'navigation'/'/'.join(taxonomy(table[k]))/'README.md')})" for k in row['children']),'']
            for field in ('required','optional'):
                if row[field]:
                    lines+=['**'+field.capitalize()+'** · '+' · '.join(
                        f"[{m.removeprefix('functional_block_').replace('_',' ')}]({link(ROOT/'parts'/m/'README.md')})" for m in row[field]),'']
            lines+=['## Examples','']
            for ex in row['examples']:
                board=ROOT/'parts'/ex['project_id']
                image=link(ROOT/ex['drawing'])
                lines+=[f"### [{ex['title']}]({link(board/'README.md')})",'',ex['note'],'',
                        f'[<img src="{image}" width="400" alt="{ex["title"]} dimensional drawing">]({image})','',
                        '[Schematic]('+link(ROOT/ex['schematic'])+') · '+(
                            '[Block diagram]('+link(board/'oomp_normalized/presentation/functional_blocks.pdf')+')'
                            if ex['blocks'] else 'Source example only'),'']
            output(file,'\n'.join(lines))
    print(len(table),'board patterns,',len(table['board_pattern']['examples']),'source examples')


if __name__=='__main__':
    publish()
