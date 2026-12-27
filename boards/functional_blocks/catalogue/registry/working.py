"""Lead-owned, append-only identifier reservations. A layout never allocates another part."""
import re
from collections import defaultdict
from functools import lru_cache
from ...common.working import ROOT, REPORT, read
from ...analysis.working import check,key
from ...nested.working import children
from ...categories.working import category
from ..ledger.working import D,load,put

REGISTRY=D/'reservations.json'


def slug(text):
    return re.sub('[^a-z0-9]+','_',text.lower()).strip('_')


def binding(b):
    return b['category_path']+':'+b['signatures']['circuit']


@lru_cache(maxsize=1)
def pilots():
    return [read(ROOT/'parts'/r['project_id']/'oomp_normalized/analysis/functional_blocks.yaml')
            for r in read(D/'snapshot.yaml')['baseline']]


@lru_cache(maxsize=1)
def registry():
    if REGISTRY.exists():
        return load(REGISTRY)
    table={}
    for d in pilots():
        for b in d['blocks']:
            match=table.setdefault(binding(b),dict(part=b['part_id'],path=b['design_path']+[b['design_name']],layouts={},source=d['short']))
            if match['part']!=b['part_id']:
                # Preserve distinct prior decisions. Never silently collapse two existing IDs.
                match['ambiguous']=True
            match['layouts'][b['signatures']['placement']]=b['layout']
    return table


@lru_cache(maxsize=1)
def expanded():
    import csv
    with (D/'queue.csv').open(encoding='utf-8-sig') as stream:
        return {r['short'] for r in csv.DictReader(stream) if r['wave'] in 'EFGHIJKL'}


def peers(d):
    # Anonymous labels identify local joins only. Distinguish their actual far ends.
    endpoints=defaultdict(list)
    roles={b['id']:b['category_path'] for b in d['blocks']}
    for c in d['components'].values():
        for p in c['pins']:
            if (p['net'] or '').startswith(('Net-(','N$')):
                parent=p['leaf'].split('/')[0]
                endpoints[p['net']].append((parent,[roles[parent],c['symbol'].split(':')[-1],
                    c['value'],p['pin'],p['name']]))
    return endpoints


def identical_reference(d):
    from ..derive.working import similar
    if d['issues'] or d['membership_method']!='machine':
        return None
    ref,_=similar(d['components'],allow_equivalent=d['short'] in {'84738c','0eba21'})
    if not ref or ref.get('issues') or len(ref['blocks'])!=len(d['blocks']):
        return None
    for a,b in zip(d['blocks'],ref['blocks']):
        if any(a[k]!=b[k] for k in ['primary','supporting','category_path','terminals','ports','units']):
            return None
        if a['signatures']['circuit']!=b['signatures']['circuit']:
            return None
    for r,c in d['components'].items():
        def names(part):
            return sorted([(p['pin'],p.get('unit'),p['name'],p['net']) for p in part['pins']],key=str)
        if names(c)!=names(ref['components'][r]):
            return None
    return ref['short']


def allocate(d):
    endpoints=peers(d) if d['evidence'].get('placed_legacy') or d['short'] in expanded()|{'892843','9bd5a1','cfc858','f65a9d'} else {}
    from ..catalog.working import validate_paths
    validate_paths([dict(board=d['short'],taxonomy=['functional_block',*b['category_path'].split('/')],
                         pattern_path=d['pattern_path']) for b in d['blocks']])
    exact=identical_reference(d)
    if exact:
        d['reference_board']=exact
    table=registry()
    used={v['part'] for v in table.values()}
    for b in d['blocks']:
        root=b['category_path'].split('/')
        for name in root:
            check(slug(name)==name,'invalid category '+name)
        try:
            b.update(category(b['category_path']))
        except ValueError:
            pass
        k=binding(b)
        if d['membership_method']=='machine' and not d['issues'] and not exact:
            boundary=[]
            for r in [b['primary'],*b['supporting']]:
                c=d['components'][r]
                pins=[]
                for p in c['pins']:
                    if p['leaf'].split('/')[0]!=b['id']:
                        continue
                    name=p['net'] or ''
                    if name.startswith('unconnected-'):
                        name='NC'
                    elif name.startswith('Net-('):
                        name='internal' if name not in b['ports'] else name
                    function=[p['pin'],p['name'],name,name in b['ports']]
                    if name in endpoints and name in b['ports']:
                        function.append(sorted([v for block,v in endpoints[name] if block!=b['id']],key=str))
                    pins.append(function)
                boundary.append([c['symbol'].split(':')[-1],sorted(pins,key=str)])
            b['signatures']['boundary']=key(boundary)
            k+=':ports:'+b['signatures']['boundary']
            b['reuse_basis']='Same role path, terminal groups, values and ordered boundary functions'
        if exact:
            b['reuse_basis']='Verified device selections, named pins, units, terminal groups and ports against '+exact
        agreed={('4c5606','B3'):('0c4fe4','B4'),('fa6d88','B5'):('a1aca7','B5')}
        if (d['short'],b['id']) in agreed:
            source,block=agreed[d['short'],b['id']]
            original=next(n for p in pilots() if p['short']==source for n in p['blocks'] if n['id']==block)
            check(b['category_path']==original['category_path'] and
                  b['signatures']['resistor_symmetric']==original['signatures']['resistor_symmetric'],'resistor binding')
            k=binding(original)
            b['reuse_basis']='Verified role order and chip resistor reversal'
        if d['short'] in ('8309b6','aa77f9') and b['id']=='B1':
            contact=d['components'][b['primary']]
            nets={p['pin']:p['net'] for p in contact['pins']}
            check(nets['1'] in ('5.0V','VCC') and nets['2'] in ('AOUT','OUT') and nets['3']=='GND'
                  and contact['oomp_id']=='electronic_connector_header_2_54_mm_pitch_through_hole_3_pin','analog header binding')
            k='connector/header:analog_power_output_ground'
            b['reuse_basis']='Identical matched three-pin header with power, analog output and return on 1, 2 and 3'
        if table.get(k,{}).get('ambiguous') or d['issues'] or b['category_path'].startswith('unresolved/'):
            k+=':'+d['short']+':'+b['id']
        if k not in table:
            tag=slug(d['owner'])[:4]+'_'+d['short']
            path=['functional_block',*root,slug(d['owner']),tag]
            if k=='connector/header:analog_power_output_ground':
                path=['functional_block','connector','header','sparkfun','spar_8309b6']
            if '_'.join(path) in used and k!='connector/header:analog_power_output_ground':
                path[-1]+='_'+b['id'].lower()
                root_tag=path[-1]
                revision=1
                while '_'.join(path) in used:
                    revision+=1
                    path[-1]=root_tag+'_revision_'+str(revision)
            name='_'.join(path)
            if k=='connector/header:analog_power_output_ground' and name in used:
                table[k]=next(e for e in table.values() if e['part']==name)
            else:
                check(name not in used,'ID collision '+name)
                table[k]=dict(part=name,path=path,layouts={},source=d['short'])
            used.add(name)
        entry=table[k]
        layouts=entry['layouts']
        placement=b['signatures']['placement']
        if placement not in layouts:
            layouts[placement]='layout_%03d'%(1+max([int(n.split('_')[-1]) for n in layouts.values()]+[0]))
        b.update(design_path=entry['path'],part_id=entry['part'],layout=layouts[placement],
                 reused_from=entry['source'] if entry['source']!=d['short'] else None,
                 children=children(b,d['components']) if d['membership_method']=='proposal' else b.get('nested',[]))
        check('_'.join(b['design_path'])==b['part_id'],'taxonomy')
    put(REGISTRY,table)
