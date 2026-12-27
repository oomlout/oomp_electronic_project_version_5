"""Catalogue navigation and comparisons. Preserve the ten baseline records verbatim."""
import os, io, csv
from project_config import PAGES_URL
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from collections import Counter,defaultdict
from ...common.working import ROOT,LIB,CONFIG,read
from ...navigation.working import taxonomy
from ...patterns.working import records
from ..ledger.working import D,load,put,check,base,current


def link(folder,path):
    return os.path.relpath(path,folder).replace('\\','/')


def empty_patterns(rows):
    # No fictitious block in the MCP index for empty electrical inventories.
    for row in rows:
        state=current(row)
        if state.get('rendered') and state['status']!='blocked' and state.get('blocks')==0:
            data=load(base(row)/'analysis/functional_blocks.yaml')
            yield dict(title=row['title'],project=row['project_id'],board=row['short'],pattern_path=data['pattern_path'],
                       taxonomy=[],block='Overview',layout='n/a',part=None,review=data['review_status'])


from functools import lru_cache


@lru_cache(maxsize=1)
def canonical():
    names=read(LIB/'index.yaml')['parts']
    paths={name:taxonomy(read(LIB/name/'working.yaml')) for name in names}
    for item in read(CONFIG/'board_patterns.yaml'):
        paths['_'.join(item['path'])]=item['path']
    return paths


def validate_paths(items):
    paths=dict(canonical())
    for item in items:
        for path in (item['taxonomy'],item['pattern_path']):
            for i in range(1,len(path)+1):
                branch=path[:i]
                key='_'.join(branch)
                prior=paths.setdefault(key,branch)
                check(prior==branch,'ambiguous taxonomy '+item['board']+' '+str((prior,branch)))
    return paths


def build(items,rows,batch,marked):
    paths={}
    occurrences=defaultdict(list)
    children=defaultdict(set)
    patterns=set()
    for x in [*items,*empty_patterns(rows)]:
        for path in [x['taxonomy'],x['pattern_path']]:
            for i in range(1,len(path)+1):
                branch=path[:i]
                name='_'.join(branch)
                check(paths.setdefault(name,branch)==branch,'ambiguous path '+name)
                if i>1:
                    children['_'.join(branch[:-1])].add(name)
                if branch[0]=='board_pattern':
                    if (x['project'],name) in patterns:
                        continue
                    patterns.add((x['project'],name))
                occurrences[name].append(x)
    previous=load(D/'parts.json') if (D/'parts.json').exists() else {}
    baseline=set(canonical())
    retired=load(D/'superseded.json') if (D/'superseded.json').exists() else {}
    for name in previous.keys()-paths.keys():
        if name in baseline:
            continue
        if name.startswith('functional_block'):
            retired[name]=dict(previous[name],status='superseded',examples=[],children=[],
                previous_examples=previous[name]['examples'])
            continue
        folder=ROOT/'parts'/name
        path=previous[name]['path']
        check(read(folder/'working.yaml')==previous[name],'changed part '+name)
        retired[name]=dict(previous[name],status='superseded',examples=[],children=[],
                           previous_examples=previous[name]['examples'])
        put(folder/'working.yaml',retired[name])
        for location in [folder,ROOT/'navigation'/Path(*path)]:
            doc=location/'README.md'
            put(doc,marked(doc,'# Superseded proposal\n\nThe current evidence no longer supports this assignment. See the [live inventory]('+link(location,D/'parts.json')+').'))
    for key in paths:
        if key in retired:
            previous[key]=retired.pop(key)
    put(D/'superseded.json',retired)
    # Each branch owns its own two folders. Merge results in the original order.
    def prepare_branch(name):
        path=paths[name]
        hits=occurrences[name]
        is_pattern=path[0]=='board_pattern'
        is_design=not is_pattern and name==hits[0]['part']
        folder=ROOT/'parts'/name
        nav=ROOT/'navigation'/Path(*path)
        example=hits[0]
        title=example['role'] if is_design else path[-1].replace('_',' ').capitalize()
        record=dict(id=name,path=path,kind='pattern' if is_pattern else 'design' if is_design else 'family',
            ideal=None,children=sorted(children[name]),examples=[dict(board=x['board'],block=x['block'],layout=x['layout'],
            part=x['part'],review=x['review']) for x in hits],**{'taxonomy_'+str(i):k for i,k in enumerate(path,1)})
        if is_design:
            record['placements']={x['layout']:x['signatures']['placement'] for x in hits}
        # Keep the evidence registry keyed by historic design IDs. Only the
        # canonical functions and their numbered examples are materialised.
        if not is_pattern:
            return name,record
        page='CATALOGUE.md' if name in baseline else 'README.md'
        from ..ledger.working import local_view
        if any(local_view(x['board'])!='functional_blocks.html' for x in hits):
            record['local_links']={x['board']:local_view(x['board']) for x in hits if local_view(x['board'])!='functional_blocks.html'}
        if previous.get(name)==record and (folder/page).exists() and (nav/page).exists():
            return name,record
        if name not in baseline:
            f=folder/'working.yaml'
            if f.exists() and load(f) not in [record,previous.get(name)]:
                raise ValueError('preserve manual record '+name)
            put(f,record)
        else:
            put(folder/'catalogue.yaml',record)
        for loc in (folder,nav):
            def rel(target):
                return link(loc,target)
            image=ROOT/'parts'/example['project']/'oomp_normalized/presentation/functional_blocks.png'
            heading='## Catalogue examples' if name in baseline or ((loc/'README.md').exists() and
                (loc/'README.md').read_bytes().lstrip().startswith(b'#')) else '# '+title
            md=[heading,'',f'**{len({x["board"] for x in hits})} boards** · {len(hits)} examples · No ideal selected',
                '',f'[{name}]({rel(folder/"README.md")})','',f'[![Example from {example["board"]}]({rel(image)})]({rel(image)})','']
            if len(path)>1:
                parent=ROOT/'navigation'/Path(*path[:-1])/'README.md'
                md.extend([f'[Parent category]({rel(parent)})',''])
            if children[name]:
                md.extend(['### Subcategories',''])
                for child in sorted(children[name]):
                    target=ROOT/'navigation'/Path(*paths[child])/'README.md'
                    md.append(f'- [{paths[child][-1]}]({rel(target)})')
                md.append('')
            md.extend(['### Compare boards','','| Board | Block | Layout | Review |','|---|---|---|---|'])
            seen=set()
            for x in hits:
                if not is_design and x['board'] in seen:
                    continue
                seen.add(x['board'])
                p=ROOT/'parts'/x['project']
                html=PAGES_URL+'/parts/'+x['project']+'/functional_blocks.html#'+x['block']
                if x['part'] is None:
                    html=html.split('#')[0]
                md.append(f"| [{x['title'].replace('|','/')} · {x['board']}]({rel(p/'README.md')}) | [{x['block']}]({html}) | {x['layout']} | {x['review']} |")
            file=loc/('CATALOGUE.md' if name in baseline else 'README.md')
            put(file,marked(file,'\n'.join(md)))
        info='catalogue.yaml' if name in baseline else 'working.yaml'
        ai=folder/('CATALOGUE_AI.md' if name in baseline else 'README_AI.md')
        put(ai,marked(ai,f"""## Catalogue evidence

[{name}]({info}) has {len(hits)} local examples. Look up each board and block with `search_functional_blocks`. Each placement belongs to the same design only when its binding agrees. Compare schematic positions and whole-net routing separately. Keep inferred roles and unknown hardware explicit."""))
        return name,record
    check(len({name.casefold() for name in paths})==len(paths),'overlapping catalogue branches')
    with ThreadPoolExecutor(max_workers=4) as pool:
        table=dict(pool.map(prepare_branch,paths))
    put(D/'parts.json',table)
    from ...examples.working import refresh
    refresh()


def missing(rows):
    by_part=defaultdict(list)
    for row in rows:
        r=current(row)
        if not r.get('rendered') or r['status']=='blocked':
            continue
        from ..ledger.working import indexed_file
        for part in indexed_file(row,'backlog'):
            by_part[tuple(part[:3])].append((r['short'],part[3]))
    stream=io.StringIO(newline='')
    w=csv.writer(stream,lineterminator='\n')
    w.writerow(['rank','boards','occurrences','value','footprint','candidate_only','examples'])
    ordered=sorted(by_part.items(),key=lambda item:(-len(set(k for k,r in item[1])),-len(item[1]),item[0]))
    for rank,((value,fp,candidate),occ) in enumerate(ordered,1):
        w.writerow([rank,len(set(k for k,r in occ)),len(occ),value,fp,candidate,' '.join(k+'/'+r for k,r in occ)])
    put(D/'missing_components.csv',stream.getvalue())
