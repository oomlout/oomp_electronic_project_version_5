"""Illustrate each supported category with a real, explicitly non-ideal descendant."""
from pathlib import Path
import os
from project_config import PAGES_URL
from ..categories.working import trail
from ..common.working import ROOT, LIB, CONFIG, save, read
from ..analysis.working import check

NAV=ROOT/'navigation'


def taxonomy(r):
    return [r[f'taxonomy_{i}'] for i in range(1,16) if r.get(f'taxonomy_{i}')]


def title(r):
    name=taxonomy(r)[-1]
    if r['kind']=='design':
        return name
    return name.replace('_',' ').replace('3 3 volt','3.3 V').replace('ap2112k','AP2112K').capitalize().replace('I2c','I2C').replace('Usb','USB')


def representatives(results,records):
    overrides=read(CONFIG/'representatives.yaml')
    table={(d['project_id'],b['id']):(d,b) for d,*_ in results for b in d['blocks']}
    check(set(overrides)<=set(records),'Unknown representative category')
    for pid,record in records.items():
        options={}
        for r in record['occurrences']:
            d,b=table[r['project_id'],r['block']]
            options[d['short']+'/'+b['id']]=(d,b)
        choice=overrides.get(pid,{})
        example=choice.get('example') or next(iter(options),None)
        ideal=choice.get('ideal')
        check(not ideal or ideal in options, 'Ideal must be a descendant of '+pid)
        check(not example or example in options,'Example must be a descendant of '+pid)
        record['ideal']=ideal
        record['representative']=None
        if example:
            d,b=options[example]
            record['representative']=dict(example=example,part=b['part_id'],title=d['title'],block=b['label'],
                layout=b['layout'],source=d['source_label'],preview=f"parts/{b['part_id']}/oomp_normalized/presentation/{b['layout']}_{d['short']}.webp")


def url(src,dest):
    return Path(os.path.relpath(dest,src.parent)).as_posix()


def gallery(record,records,file,navigation=False):
    def destination(r):
        if navigation:
            return NAV.joinpath(*taxonomy(r),'README.md')
        return ROOT/'parts'/r['id']/'README.md'
    lines=[]
    chosen=record['representative']
    if chosen:
        png=url(file,ROOT/chosen['preview'])
        page=PAGES_URL.rstrip('/')+'/parts/'+chosen['part']+'/index.html#'+chosen['example']
        caption=chosen['title']+' · '+chosen['block']+' · '+chosen['layout']
        lines += [f'**Example** · [{caption}]({page})','',f'[<img src="{png}" width="520" alt="{caption}">]({page})','']
        if record['ideal']:
            lines+=['Reviewed ideal · '+record['ideal'],'']
    entries=[records[c] for c in record['children']]
    shown=[r for r in entries if r['representative']]
    other=[r for r in entries if not r['representative']]
    if shown:
        lines+=['## Explore','']
        for i in range(0,len(shown),3):
            batch=shown[i:i+3]
            links=[]
            pics=[]
            for r in batch:
                link=url(file,destination(r))
                prev=r['representative']
                links.append(f"[{title(r)}]({link}) · {r['category'].capitalize()} · {r['board_count']}")
                pics.append(f'[<img width="245" src="{url(file,ROOT/prev["preview"])}" alt="{prev["title"]}">]({link})')
            lines+=['| '+' | '.join(links)+' |','|'+' :---: |'*len(batch),'| '+' | '.join(pics)+' |','']
    if other:
        lines+=['### Awaiting examples','']
        lines+=[' · '.join(f'[{title(r)}]({url(file,destination(r))})' for r in other),'']
    return lines


def publish_navigation(records=None,write=True):
    from ..examples.working import NUMBERS
    if NUMBERS.exists():
        # Standalone navigation generation owns the published functions and alias pages.
        if records is None:
            from ..examples.working import dataset
            from ..examples.navigation import navigation
            navigation(dataset(),check=not write)
        from ..patterns.working import publish
        publish(write=write)
        return
    if records is None:
        if not (LIB/'index.yaml').is_file():return
        records={pid:read(LIB/pid/'working.yaml') for pid in read(LIB/'index.yaml')['parts']}
    def output(file,text):
        if write:
            save(file,text)
        else:
            check(file.read_text(encoding='utf8')==text,str(file))
    for pid,r in records.items():
        file=NAV.joinpath(*taxonomy(r),'README.md')
        current=title(r)
        if r['kind']=='design':
            current+=' · '+r['representative']['block']
        lines=['# '+current,'','[Up one level](../README.md) · [Module record]('+url(file,ROOT/'parts'/pid/'README.md')+')','']
        lines+=[trail(r,taxonomy(r)),'']
        lines+=gallery(r,records,file,True)
        if not r['representative']:
            lines+=['Awaiting an assigned design.','']
        if r['kind']=='design':
            for layout in r['layouts']:
                for ex in layout['examples']:
                    key=ex['project']+'/'+ex['block']
                    link=f"{PAGES_URL.rstrip('/')}/parts/{pid}/index.html#{key}"
                    lines+=[f"- [{ex['source_name']} · {layout['name']}]({link})"]
        output(file,'\n'.join(lines)+'\n')
    from ..patterns.working import publish
    publish(write=write)
    root=NAV/'README.md'
    text=root.read_text(encoding='utf8')
    start='<!-- oomp-modules:start -->'
    end='<!-- oomp-modules:end -->'
    before,sep,rest=text.partition(start)
    after=rest.split(end,1)[1] if sep else ''
    sample=records['functional_block']['representative']
    section='\n'.join([start,'## [Board patterns](board_pattern/README.md)','',
        '[MCUs](board_pattern/mcu/README.md) · [Sensors](board_pattern/sensor/README.md) · [E-paper](board_pattern/display/e_paper/README.md)','',
        '## [Functional blocks](functional_block/README.md)','',
        f'[<img src="../{sample["preview"]}" alt="Example circuit" width="370">](functional_block/README.md)','',end])
    output(root,before.rstrip()+'\n\n'+section+after.rstrip()+'\n')
