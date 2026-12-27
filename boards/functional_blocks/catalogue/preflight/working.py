"""Dry-run reviewer proposals before allocation. All profile changes live in this process only."""
import argparse,json,sys
from pathlib import Path
from ..ledger.working import D,HERE,read,load,check,hash_object
from ..families.working import profile
from ..intake.working import inspect
from ..partition.working import partition
from ..headers.working import OVERRIDES,describe
from ..catalog.working import canonical
import csv


def check_groups(spec):
    for path,label,refs,why in spec.get('groups',[]):
        check(isinstance(refs,list) and len(refs)>1 and len(set(refs))==len(refs),
              'group needs distinct references, use refs for a single role: '+label)
        check(path and why.strip(),'empty group '+label)


def inspect_roles(d):
    alerts=[]
    for b in d['blocks']:
        if b['category_path'].startswith('unresolved/'):
            alerts.append('unresolved block '+b['primary'])
        for n in b.get('nested',[]):
            if n['module'].startswith('unresolved_'):
                alerts.append('unresolved child '+' '.join(n['refs']))
    return alerts


def check_path(index,path):
    for i in range(1,len(path)+1):
        branch=path[:i]
        key='_'.join(branch)
        prior=index.setdefault(key,branch)
        check(prior==branch,'use existing path '+ '/'.join(prior)+' for '+key)


def check_board(row,decision,index):
    check_groups(profile(row['wave']).get(row['short'],{}))
    data=partition(row,inspect(row),decision)
    findings=inspect_roles(data)
    check_path(index,data['pattern_path'])
    for b in data['blocks']:
        check_path(index,['functional_block',*b['category_path'].split('/')])
    records=describe(data)
    for x in records:
        if x['inference']=='unresolved':
            findings.append('check header '+x['ref'])
    return dict(short=row['short'],analysis_sha256=hash_object(data),alerts=findings,issues=data['issues'],
                headers=[(x['ref'],x['purpose']) for x in records])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('selection',nargs='+',help='Batch or board short IDs')
    p.add_argument('--scratch',type=Path,help='Directory with proposals.json and optional header_proposals.json')
    args=p.parse_args()
    selections=set(args.selection)
    rows=list(csv.DictReader((D/'queue.csv').open(encoding='utf-8-sig')))
    check(selections<={r[t] for r in rows for t in ('short','batch')},'unknown assignment')
    decisions=read(HERE/'decisions.yaml')
    index=dict(canonical())
    for record in load(D/'parts.json').values():
        check_path(index,record['path'])
    if args.scratch:
        proposed=load(args.scratch/'proposals.json')
        h=args.scratch/'header_proposals.json'
        labels=load(h) if h.exists() else {}
    failed=False
    for row in rows:
        k=row['short']
        if not {k,row['batch']}&selections:
            continue
        try:
            if args.scratch:
                profile(row['wave'])[k]=proposed[k]
                if k in labels:
                    OVERRIDES[k]=labels[k]
            result=check_board(row,decisions.get(k,{}),index)
            failed=failed or bool(result['alerts'])
        except Exception as exc:
            result=dict(short=k,error=type(exc).__name__+' '+str(exc))
            failed=True
        print(json.dumps(result,ensure_ascii=True),flush=True)
    sys.exit(int(failed))


if __name__=='__main__':
    main()
