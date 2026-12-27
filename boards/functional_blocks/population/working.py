"""Materialize OOMP functional block records without changing the board inventory."""
from io import BytesIO
from pathlib import Path
from PIL import Image
import pymupdf as pdf
from project_config import PAGES_URL
from ..analysis.working import check
from ..common.working import ROOT, LIB, read, save
from ..web.working import group
from ..navigation.working import gallery, taxonomy, trail
from ..nested.working import numbers, children


def label(pid):
    return pid.removeprefix('functional_block_').replace('_',' ').replace('3 3 volt','3.3 V').capitalize()


def thumbnail(base,page):
    with pdf.open(base/'presentation/functional_block_details.pdf') as doc:
        pix=doc[page].get_pixmap(matrix=pdf.Matrix(1.45,1.45))
    buf=BytesIO()
    Image.frombytes('RGB',(pix.width,pix.height),pix.samples).save(buf,'WEBP',lossless=True)
    return buf.getvalue()


def populate(results,records,write=True):
    from ..examples.working import NUMBERS, refresh
    if NUMBERS.is_file():
        selected={r['part_id'] for d,*_ in results for r in d['blocks']}
        refresh(verify=not write,pilot_ids=selected)
        return
    lookup={(d['project_id'],b['id']):(d,b,base,i) for d,base,*_ in results for i,b in enumerate(d['blocks'])}
    site=PAGES_URL.rstrip('/')
    aliases=numbers(results)
    start='<!-- functional-block:start -->'
    end='<!-- functional-block:end -->'

    def publish(file,content,managed=False):
        if managed:
            segment=start+'\n'+content.rstrip()+'\n'+end+'\n'
            old=file.read_text(encoding='utf8') if file.exists() else ''
            if start in old:
                check(old.count(start)==old.count(end)==1,str(file))
                segment=old.split(start)[0]+segment.rstrip()+old.split(end)[1]
            elif old:
                segment=old.rstrip()+'\n\n'+segment
            content=segment.encode()
        if write:
            save(file,content)
        else:
            check(file.is_file() and file.read_bytes()==content,str(file))

    for pid,record in records.items():
        dest=ROOT/'parts'/pid
        src=LIB/pid/'working.yaml'
        if (dest/'working.yaml').exists():
            check(read(dest/'working.yaml').get('id')==pid, 'Conflicting module '+pid)
        check(read(src)==record, str(src))
        hits=[lookup[(r['project_id'],r['block'])] for r in record['occurrences']]
        extra={}
        if record['kind']=='design':
            extra['display_index']=aliases[pid]
            extra['nested_modules']=[dict(board=d['short'],block=b['id'],children=children(b,d['components'])) for d,b,_,_ in hits]
            extra['layout_count']=len(record['layouts'])
        import yaml
        publish(dest/'working.yaml',yaml.dump(dict(record,**extra),Dumper=yaml.CSafeDumper,allow_unicode=True,sort_keys=False).encode())
        name=label(pid)
        if record['kind'] in ('family','designer','design','layout') and hits:
            d,b,_,_=hits[0]
            name=b['label']+' · '+b['description']
            if extra.get('display_index'):
                name+=' · '+extra['display_index']
        lines=['# '+name,'',f'{record["kind"].capitalize()} · {record["board_count"]} boards · {len(hits)} occurrences','']
        lines+=[trail(record,taxonomy(record)),'']
        parent=record['parent_id']
        if parent:
            lines+=['[Parent module](../'+parent+'/README.md) · [All functional blocks](../functional_block/README.md)','']
        if record['kind']!='design':
            lines+=gallery(record,records,dest/'README.md')
        if hits and record['kind']=='design':
            d,b,base,i=hits[0]
            mode=record['kind']
            direct=mode=='design'
            targets=hits[:]
            if len({group(t[1]['category_path']) for t in hits})==1:
                targets.extend(v for v in lookup.values() if v not in hits and
                               group(v[1]['category_path'])==group(b['category_path']))
            if direct:
                for project,entry,folder,n in hits:
                    preview=dest/f"oomp_normalized/presentation/{entry['layout']}_{project['short']}.webp"
                    publish(preview,thumbnail(folder,n))
            lines+=['## Examples','', 'Related designs are labelled separately. Open a drawing to compare schematic and placement.','']
            for ex,block,_,_ in targets:
                other=block['part_id']
                url=f"{site}/parts/{other}/index.html#{ex['short']}/{block['id']}"
                caption=ex['title']+' · '+ex['source_label']+' · '+block['layout']+' · '+block['label']
                if not any(h[1]['occurrence_id']==block['occurrence_id'] for h in hits):
                    caption+=' (related)'
                lines+=[f'[{caption}]({url}) · [Board](../{ex["project_id"]}/README.md)','']
                if 'routing' in ex and other==pid:
                    lines+=['Source footprints · '+' · '.join(r+' '+ex['components'][r]['footprint'].split(':')[-1] for r in [block['primary'],*block['supporting']]),'']
                if len(targets)<=6 or other==pid:
                    lines+=[f"[![{caption}](../{other}/oomp_normalized/presentation/{block['layout']}_{ex['short']}.webp)]({url})",'']
            if direct:
                lines+=['## Component roles','','| Reference | Value | Board face |','|---|---|---|']
                for r in [b['primary'],*b['supporting']]:
                    c=d['components'][r]
                    value=c['value'] or c['footprint'].split(':')[-1]
                    if c['part_url']:
                        status='Candidate · ' if c['candidate_id'] else ''
                        identity=c['oomp_id'] or c['candidate_id']
                        value=f'{value} · {status}[{identity}]({c["part_url"]})'
                    lines.append(f'| {r} | {value} | {c["side"]} |')
                lines+=['',d['review_required'],'']
        if not hits:
            lines+=['No examples assigned yet.','']
        lines+=['','[AI notes](README_AI.md) · [Record](working.yaml)','']
        publish(dest/'README.md','\n'.join(lines),True)
        ai=['# '+name,'',f'`{pid}`','',f'[Library record](../../functional_block_parts/{pid}/working.yaml) · [Guide](../../boards/functional_blocks/AGENTS.md)','',
            'Generated from the local functional block library. Edit the membership packet and rerun `python -m boards.functional_blocks.working`. Component groupings are inferred. Inspect assigned units and terminal membership in the source analysis before reusing them.','']
        ai.extend(f'- [{d["short"]} {b["id"]}](../{d["project_id"]}/oomp_normalized/analysis/functional_blocks.yaml) · {b["category_path"]}' for d,b,_,_ in hits)
        publish(dest/'README_AI.md','\n'.join(ai),True)
    print(len(records),'functional module folders', 'populated' if write else 'checked')


if __name__=='__main__':
    from ..working import load
    from ..library.working import build
    projects=load()
    populate(projects,build(projects,write=False))
