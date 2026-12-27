"""Reconcile immutable electrical decisions against the generated memberships, not project titles."""
from functools import lru_cache
from collections import defaultdict
import pymupdf
from ..ledger.working import D,ROOT,load,read,digest,check,base,put,packet,utc

REV=D/'reviews'


@lru_cache(maxsize=24)
def receipt(name):
    f=REV/(name+'.json')
    return load(f),digest(f)


@lru_cache(maxsize=1)
def library():
    return load(D/'parts.json')


@lru_cache(maxsize=1)
def variants():
    grouped=defaultdict(set)
    for e in load(D/'search.json'):
        if 'boundary' in e['signatures']:
            grouped[e['part']].add((e['path'],e['signatures']['circuit'],e['signatures']['boundary']))
    return grouped


@lru_cache(maxsize=1)
def header_index():
    return load(D/'headers/manifest.json')


def check_headers(row,d,sha):
    from ..headers.working import describe
    from ..headers.index.working import compact
    entry=header_index()[row['short']]
    check(entry['source']==sha and entry['project_id']==row['project_id'],'stale header index')
    expected=describe(d)
    check(expected==d.get('header_functions',[]) and entry['items']==compact(expected),'header role changed')
    check(len(entry['files'])==(2 if expected else 0),'header evidence files')
    for f,h in entry['files'].items():
        check(digest(ROOT/f)==h,'header evidence changed')
    return len(expected)


def gate(row,state,d,review):
    k=row['short']
    w=row['wave']
    audit=D/'audits'/(k+'.json')
    facts=load(audit)
    doc=base(row)/'analysis/functional_blocks.yaml'
    check(facts.get('sha256')==digest(doc),'rerun independent endpoint check')
    review['audit']=digest(audit)
    if w in 'GHIJKL':
        review['headers']=check_headers(row,d,facts['sha256'])
    visual,review['visual']=receipt(w+'-visual')
    check(visual['queue_sha256']==digest(D/'queue.csv'),'review inventory')
    batch=next(b for b in visual['batches'] if b['batch']==row['batch'])
    size=len(batch['records'])
    check(k in {x['short'] for x in batch['records']},'visual inventory')
    check(len(batch['visual_samples'])>=min(size,max(2,(size+9)//10)),'sample count')
    if k in visual.get('findings',{}):
        if w=='C':
            with pymupdf.open(base(row)/'presentation/functional_blocks.pdf') as pdf:
                text='\n'.join(page.get_text() for page in pdf)
            expected={'c5865a':'105mOhm','b0e3c4':'105mOhm','f4b591':'30Ohm','381743':'2.2µH','17f708':'LIS331 title and LIS3DHTR symbol disagree'}
            check(expected[k] in text,'unit or identity warning missing')
            review['visual_retest']=expected[k]
        else:
            check(k in visual.get('resolved',[]),'visual finding requires review')
    from ..component_check.working import REVISIT,corrected,RATINGS
    if k in REVISIT:
        source='K' if k in RATINGS else 'J'
        corrections,review['electrical']=receipt(source+'-prior-electrical')
        item=corrections['boards'][k]
        corrected(k,state,d,item)
        retest,review['visual_retest']=receipt(source+'-prior-visual')
        image=retest['boards'][k]
        check(image['project_id']==d['project_id'] and image['disposition']=='pass','recheck board presentation')
        check(image['sha256']==facts['sha256'],'visual evidence stale')
        for ext in ('png','pdf','html'):
            check(image[ext]==digest(base(row)/'presentation'/('functional_blocks.'+ext)),'recheck '+ext)
        passed=True
    elif w=='C' and d['evidence'].get('source_overlay'):
        check(facts.get('source_verified'),'source overlay not verified')
        fixes,review['electrical']=receipt('C-overlay-electrical')
        item=fixes['boards'][k]
        check(item['partition_sha256']==state['analysis_sha256'],'repair partition changed')
        check(item['evidence']==digest(packet(row)/'repair/notes.yaml'),'repair notes changed')
        images,review['visual_retest']=receipt('C-overlay-visual')
        snap=images['boards'][k]
        check(snap['project_id']==row['project_id'] and snap['sha256']==digest(doc) and
              snap['disposition']=='pass','repair visual acceptance')
        passed=item['disposition']=='pass' and item['design_reuse']=='pass'
    elif w=='C':
        fixes,h=receipt('C-corrections')
        if k in fixes:
            item=fixes[k]
            review['electrical']=h
            check(item['partition_sha256']==state['analysis_sha256'],'correction receipt')
            passed=item['disposition']=='accept_correction'
        else:
            name='C-early' if int(row['batch'][1:])<7 else 'C-late'
            data,review['electrical']=receipt(name)
            item=data['boards'][k]
            passed=item.get('disposition',item.get('electrical_partition'))=='pass'
            if passed:
                check(item['pins']==d['terminal_count'],'reviewed terminal count')
                reviewed=item.get('reviewed_blocks') or list(item['designs'].values())
                refs=[(x['role'],x['refs'].split() if isinstance(x['refs'],str) else x['refs'],x['circuit']) for x in reviewed]
                check(refs==[(b['category_path'],[b['primary'],*b['supporting']],b['signatures']['circuit']) for b in d['blocks']],'reviewed role signature')
                check(item['design_reuse'] in ('pass','no registry peer','consistent within reviewed scope','consistent within registry') or
                      item['design_reuse'].startswith('consistent within '),'unresolved reuse review')
    else:
        data,review['electrical']=receipt(row['batch']+'-electrical')
        item=data['boards'][k]
        passed=item['disposition']=='pass' and item['design_reuse']=='pass'
        check(item['partition_sha256']==state['analysis_sha256'],'electrical evidence changed')
    check(item['project_id']==row['project_id'],'reviewed ID')
    for b in d['blocks']:
        if 'boundary' in b['signatures']:
            check(len(variants()[b['part_id']])==1,'ambiguous reuse boundary')
    problems=list(d['issues'])+facts['problems']
    if not passed:
        problems+=item.get('reasons') or [item.get('notes') or 'Independent review held this design']
    review['limitations']=list(dict.fromkeys(map(str,problems)))
    if d['review_status']=='non-electrical':
        check(not d['blocks'] and not d['terminal_count'] and not problems and d['observations'],'non-electrical gate')
        return 'non-electrical'
    check(d['terminal_count'] or problems,'no terminal evidence')
    return 'partial' if problems else 'complete'

def placed_review(row,state,d,review):
    k=row['short']
    facts=load(D/'audits'/(k+'.json'))
    check(facts.get('sha256')==digest(base(row)/'analysis/functional_blocks.yaml'),'rerun placed audit')
    check(facts['assigned']==d['terminal_count']==d['evidence']['placed_legacy']['terminals'],'recovered terminal count')
    review['audit']=digest(D/'audits'/(k+'.json'))
    review['headers']=check_headers(row,d,facts['sha256'])
    electrical,review['electrical']=receipt('R-placed-electrical')
    images,review['visual']=receipt('R-placed-visual')
    item=electrical['boards'][k]
    image=images['boards'][k]
    check(item['project_id']==image['project_id']==row['project_id'],'recovered identity')
    check(item['partition_sha256']==state['analysis_sha256'],'recovered membership changed')
    check(item['pins']==d['terminal_count'] and item['blocks']==len(d['blocks']),'reviewed coverage')
    check(image['sha256']==facts['sha256'] and image['disposition']=='pass','review recovered drawing')
    for ext in ('png','pdf','html'):
        check(image[ext]==digest(base(row)/'presentation'/('functional_blocks.'+ext)),'recheck '+ext)
    for b in d['blocks']:
        if 'boundary' in b['signatures']:
            check(len(variants()[b['part_id']])==1,'ambiguous reuse boundary')
    issues=d['issues']+facts['problems']
    if item['disposition']!='pass' or item['design_reuse']!='pass':
        issues+=item.get('reasons') or ['Independent review unresolved']
    review['limitations']=list(dict.fromkeys(issues))
    return 'partial' if issues else 'complete'

