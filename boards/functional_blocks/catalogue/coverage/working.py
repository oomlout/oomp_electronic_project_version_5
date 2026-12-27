"""Reconcile the latest ledger with historical batch events without changing assignments."""
import json
from collections import Counter,defaultdict
from datetime import datetime
from ..ledger.working import D,ROOT,load,put,current,check,digest

def totals(items):
    return {key:round(sum(s.get(key) or 0 for s in items),3) for key in
            ('terminals','blocks','matched','candidates','unknown','duration_s','bytes')}


def report(rows,wave):
    cohort=[current(r) for r in rows if r['wave']==wave]
    seen={r['short'] for r in cohort}
    all_hits=load(D/'search.json')
    baseline=load(D.parent.parent/'block_search.json')
    first={x['part'] for x in baseline}
    order='RBCDEFGHIJKL'
    prior={x['short'] for x in rows if order.index(x['wave'])<order.index(wave)}
    first.update(x['part'] for x in all_hits if x['board'] in prior)
    hits=defaultdict(list)
    for x in all_hits:
        if x['board'] in seen:
            hits[x['board']].append(x)
    assigned=set()
    approved=set()
    accepted=0
    for s in cohort:
        k=s['short']
        if s['status']!='blocked':
            check(len(hits[k])==s['blocks'],'missing index entry '+k)
        if s['status'] in ('complete','non-electrical'):
            check(s['review'] and s['stage']=='reviewed' and not s.get('lease'),'missing review '+k)
        for hit in hits[k]:
            assigned.add(hit['part'])
            if s['status']=='complete':
                accepted+=1
                approved.add(hit['part'])
    phases=Counter()
    timing=defaultdict(float)
    failures=[]
    started=ended=None
    for line in (D/'events.jsonl').read_bytes().splitlines():
        e=json.loads(line)
        if not e['batch'].startswith(wave):
            continue
        phases[e['stage']]+=1
        started=started or e['updated']
        ended=e['updated']
        if e['stage']=='checkpoint':
            timing[e['batch']]+=e['duration_s'] or 0
            if e['status']=='blocked':
                failures.append(e)
    groups={}
    for field in ('batch','source','complexity'):
        groups[field]={}
        for value in sorted({r[field] for r in cohort}):
            subset=[s for s in cohort if s[field]==value]
            groups[field][value]=dict(projects=len(subset),status=dict(Counter(s['status'] for s in subset)),**totals(subset))
    result=dict(wave=wave,queue_sha256=digest(D/'queue.csv'),assignments=len(cohort),
        stage=dict(phases),status=dict(Counter(s['status'] for s in cohort)),first_event=started,last_event=ended,
        span_seconds=round((datetime.fromisoformat(ended)-datetime.fromisoformat(started)).total_seconds(),3),
        attempts_seconds={k:round(v,3) for k,v in timing.items()},latest_stages=totals(cohort),
        design_counts=dict(proposed_and_accepted=len(assigned),accepted_occurrences=accepted,
            new_among_accepted=len(approved-first),reused_among_accepted=accepted-len(approved-first)),
        by=groups,failed_attempts=failures,contacts=['contacts/'+b+'.png' for b in groups['batch']],
        limits='Elapsed span includes waits and subsequent repairs. Bytes cover per-board artifacts only. Latest stages exclude earlier retries.')
    put(D/'coverage'/(wave+'.json'),result)
    return result


if __name__=='__main__':
    import sys
    from ..ledger.working import inventory,cache_states
    rows,*_=inventory()
    cache_states()
    for w in sys.argv[1:]:
        result=report(rows,w)
        print(w,result['status'],result['design_counts'])
