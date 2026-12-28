"""Derived cross-board lookup, missing component queue and local board links."""
from ..examples.working import relative
from collections import defaultdict
import json
from project_config import PAGES_URL
from ..analysis.working import check
from ..common.working import ROOT, REPORT, save, read


def publish_harvest(results, selected, write=True):
    index=[]
    missing=defaultdict(list)
    coverage=[]
    wave=REPORT/'harvest/wave_a'
    def put(file,content):
        if write:
            save(file,content)
        elif isinstance(content,str):
            check(file.read_bytes()==content.encode(),str(file))
        else:
            check(read(file)==content,str(file))

    for data,base,*_ in results:
        short=data['short']
        parts=data['components']
        for b in data['blocks']:
            refs=[b['primary'],*b['supporting']]
            index.append(dict(board=short,project=data['project_id'],title=data['title'],
                block=b['id'],role=b['label'],part=b['part_id'],layout=b['layout'],
                category=b['category'],path=b['category_path'],pattern=data.get('board_pattern'),
                references=refs,components=[parts[r]['oomp_id'] or parts[r]['value'] for r in refs],
                nets=sorted(b['terminals']),analysis=(base/'analysis/functional_blocks.yaml').relative_to(ROOT).as_posix()))
        if short not in selected:
            continue
        items={k:c for k,c in parts.items() if c['physical_bom']}
        for ref,c in items.items():
            if c['oomp_id']:
                continue
            name=c['candidate_id'] or next((n for n in ('BME680','BMP384','BME280') if n in c['value']),c['value'])
            missing[name].append(dict(board=short,ref=ref,value=c['value'],footprint=c['footprint'],
                                      candidate=c['candidate_id']))
        route=data['routing']
        coverage.append(dict(board=short,blocks=len(data['blocks']),references=len(parts),bom=len(items),
            matched=sum(bool(c['oomp_id']) for c in items.values()),
            candidates=sum(bool(c['candidate_id']) for c in items.values()),
            terminals=route['terminals'],netted=route['terminals']-len(route['unassigned_net']),
            nets=len(route['routes']),track_mm=round(sum(v['length_mm'] for v in route['routes'].values()),2),
            vias=sum(v['vias'] for v in route['routes'].values())))
        from ..circuits.working import published
        pattern=published()[short]["pattern_example"]
        section=['## Functional blocks','',
                 f'[Board pattern](../{pattern}/README.md) · [Interactive comparison]({PAGES_URL.rstrip("/")}/parts/{data["project_id"]}/functional_blocks.html) · [Component details](oomp_normalized/presentation/functional_block_details.pdf)','',
                 '[<img src="oomp_normalized/presentation/functional_blocks.png" width="680" alt="Functional block diagram">](oomp_normalized/presentation/functional_blocks.pdf)','',
                 data['observations']+' '+data['review_required']]
        ai=['## Functional block evidence','',
            '[Terminal assignments and whole-net routing](oomp_normalized/analysis/functional_blocks.yaml) · '
            f'[Harvest notes](../../report/functional_blocks/harvest/wave_a/{short}/notes.yaml)','',
            'Use the schematic-to-PCB mapping in routing.routes. Track lengths omit zone fills and via barrels. Inspect jumpers on hardware.','']
        ai.extend(f"- {b['id']} [{b['part_id']}](../{relative(b['part_id'])}/README.md) · {b['layout']}" for b in data['blocks'])
        for name,lines in [('README.md',section),('README_AI.md',ai)]:
            f=base.parent/name
            old=f.read_bytes()
            start,end=b'<!-- oomp:blocks:start -->',b'<!-- oomp:blocks:end -->'
            check(old.count(start)==old.count(end)<=1,f)
            before,sep,tail=old.partition(start)
            chunk=start+b'\n'+'\n'.join(lines).encode()+b'\n'+end
            body=before+chunk+tail.split(end,1)[1] if sep else old+b'\n'+chunk+b'\n'
            if write:
                save(f,body)
            else:
                check(old==body,f)
    backlog=[dict(component=name,boards=len({v['board'] for v in hits}),instances=len(hits),
                  action='review connector match' if hits[0]['candidate'] else 'add sensor to library',
                  evidence=hits) for name,hits in missing.items()]
    backlog.sort(key=lambda b:(-b['boards'],-b['instances'],b['component']))
    put(wave/'missing_components.yaml',backlog)
    put(wave/'coverage.yaml',coverage)
    put(REPORT/'block_search.json',json.dumps(index,sort_keys=True,ensure_ascii=False,indent=1)+'\n')
