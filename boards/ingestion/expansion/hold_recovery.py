"""Summarise retried intake receipts without changing historical events or promoting boards."""
from collections import Counter
from datetime import datetime,timezone
import json
from .inventory import all_rows,D,put,receipt


def state(item,current):
    if item['status']!='hold' or item.get('stage')=='eligibility':
        return item['status'],item.get('error','')
    if current.get('decision')=='local analysis':
        return 'reopened','Queued for board checks'
    return item['status'],current.get('error',item.get('error',''))


def report(ledger=None):
    if ledger is None:ledger=json.loads((D/'ledger.json').read_bytes())
    previous={}
    for line in (D/'events.jsonl').read_text('utf-8-sig').splitlines():
        entry=json.loads(line)
        if entry['status']=='hold':previous.setdefault(entry['key'],entry.get('error',''))
    records=[]
    for raw in all_rows():
        k=raw['key']
        if k not in ledger:continue
        v=ledger[k]
        if k not in previous and not v.get('legacy_reviewed') and v['status']!='hold':continue
        current=receipt(raw) if v['status']=='hold' else {}
        status,reason=state(v,current)
        records.append(dict(rank=raw['rank'],key=k,board=v['title'],status=status,
                            earlier=previous.get(k,'Legacy conversion advisory'),detail=reason,
                            legacy=bool(v.get('legacy_reviewed'))))
    counts=Counter(r['status'] for r in records)
    legacy=Counter(r['status'] for r in records if r['legacy'])
    out=D/'reports'
    utc=datetime.now(timezone.utc).isoformat(timespec='seconds')
    put(out/'hold_recovery.json',dict(utc=utc,states=counts,legacy=legacy,boards=records))
    lines=['# Hold recovery','',utc,'',
           'Only projects reached by the supervisor appear here. A reopened project still needs board checks. Local verification precedes integration.','',
           ' · '.join(f'{n} {s}' for s,n in sorted(counts.items())),'',
           'Legacy rechecks include '+' and '.join(f'{n} {s}' for s,n in sorted(legacy.items()))+'.','',
           '[All scope reviews](hardware_scope.md) · [Cache search](legacy_cache.md) · [Recovery data](hold_recovery.json)','',
           '| Rank | Project | Current state | Current detail | Earlier reason |','|---:|---|---|---|---|']
    for r in records:
        lines.append('| '+' | '.join(str(r[k]).replace('|','/').replace('\n',' ') for k in ('rank','board','status','detail','earlier'))+' |')
    put(out/'hold_recovery.md','\n'.join(lines)+'\n')
    print('Recovery',dict(counts),'legacy',dict(legacy),flush=True)


if __name__=='__main__':report()

