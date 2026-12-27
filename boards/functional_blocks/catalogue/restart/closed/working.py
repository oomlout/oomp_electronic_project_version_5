"""Keep approved waves frozen during a resume. Explicit targets still use current recipes."""
from ...ledger.working import D,load,check,current


def closed(rows,confirm):
    waves={r['wave'] for r in rows if (D/'reviews'/(r['wave']+'.md')).is_file()}
    electrical={b['short']:b for b in load(D/'reviews/B-electrical.json')['boards']} if 'B' in waves else {}
    visual=load(D/'reviews/B-visual.json')['boards'] if 'B' in waves else {}
    return verify_all(rows,waves,confirm,electrical,visual)


def verify_all(rows,waves,confirm,electrical,visual):
    # Load each large shared index once on the lead. Keep PDF retests on one thread.
    from concurrent.futures import ThreadPoolExecutor
    from ...gate.working import header_index,library,variants,receipt
    pending=[r for r in rows if r['wave'] not in waves]
    checked=[r for r in rows if r['wave'] in waves]
    if not checked:
        return pending,{}
    if len(checked)>20:
        library()
        if waves-set('BCR'):
            variants()
        if waves.intersection('GHIJKL'):
            header_index()
    pdf=receipt('C-visual')[0].get('findings',{}) if 'C' in waves else {}
    errors={}
    parallel=[r for r in checked if r['short'] not in pdf]
    def inspect_one(row):
        try:
            verify(row,confirm,electrical,visual)
        except Exception as exc:
            return row['short'],str(exc)
    for row in checked:
        if row['short'] in pdf:
            result=inspect_one(row)
            if result:
                errors[result[0]]=result[1]
    with ThreadPoolExecutor(max_workers=4) as readers:
        for position,result in enumerate(readers.map(inspect_one,parallel),1):
            if result:
                errors[result[0]]=result[1]
            if position%200==0:
                print('Resume verification',position,'of',len(parallel),len(errors),'discrepancies',flush=True)
    errors={r['short']:errors[r['short']] for r in checked if r['short'] in errors}
    print('Closed wave verification',len(rows)-len(pending)-len(errors),'accepted',len(errors),'need attention')
    for k,v in errors.items():
        print(k,'verify the evidence before explicitly rebuilding',v[:200])
    return pending,errors


def verify(row,confirm,electrical,visual):
    s=current(row)
    check(s['project_id']==row['project_id'] and s['short']==row['short'],'identity drift')
    check(s['stage']=='reviewed' and not s.get('lease'),'unfinished review')
    _,status,proof=confirm(row,electrical,visual)
    check(status==s['status'],'review status changed')
    for key in ('machine','electrical','visual','audit'):
        check(proof.get(key)==s['review'].get(key),'changed receipt '+key)
