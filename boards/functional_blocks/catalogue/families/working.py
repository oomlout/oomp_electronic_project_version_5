"""Reviewed per-wave rules for heterogeneous projects. Retain every terminal and unresolved claim."""
from functools import lru_cache
import re
from ..ledger.working import HERE,check,read
from ..adapters.working import classify

WAVES='EFGHIJKL'


@lru_cache(maxsize=8)
def profile(w):
    f=HERE/'families'/(w+'.yaml')
    return read(f) if f.exists() else {}


def detail(row):
    return profile(row['wave']).get(row['short'],{}) if row['wave'] in WAVES+'R' else {}


def active(row):
    return row['wave'] in WAVES or (row['wave']=='R' and bool(detail(row)))


def prepare(row,parts,issues):
    info=detail(row)
    if not parts and not issues:
        issues.append('No verified electrical terminals')
    check(set(info)<=set('refs pattern hold note downgrade groups overlay'.split()),'unknown profile field')
    check(set(info.get('refs',{}))<=parts.keys(),'unavailable reference')
    for r,msg in info.get('downgrade',{}).items():
        c=parts[r]
        c['match_warning']=msg
        if c['oomp_id']:
            c.update(candidate_id=c['oomp_id'],oomp_id=None)
    if info.get('hold'):
        issues.append(info['hold'])
    return info


def roles_for(row,parts,roles):
    result={r:classify(r,parts[r],path) for r,path in roles.items()}
    result.update(detail(row).get('refs',{}))
    return result


def add_groups(row,nets,add,nest):
    for spec in detail(row).get('groups',[]):
        path,title,refs,description=spec
        check(len(refs)>1 and len(set(refs))==len(refs),'invalid group '+title)
        # Require a connected subgraph and an explicit interpretation.
        reached={refs[0]}
        for i in refs:
            reached.update([r for r in refs if any(nets[o]&nets[r] for o in reached)])
        check(reached==set(refs) and description.strip(),'unsubstantiated group '+title)
        add(path,title,refs,description,nest(refs))


def update(d,info,row):
    if info.get('pattern'):
        segments=info['pattern'].split('/')
        check(all(re.fullmatch('[a-z0-9_]+',s) for s in segments),'invalid pattern path')
        d['pattern_path']=['board_pattern',*segments,row['owner'].lower()]
    if info.get('note'):
        d['observations']=info['note']+(' '+d['observations'] if d['evidence'].get('source_overlay') else '')
    if d['issues']:
        d['review_required']=' | '.join(d['issues'])
