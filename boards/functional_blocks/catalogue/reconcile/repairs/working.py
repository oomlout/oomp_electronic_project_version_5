"""Revisit R with the final evidence rules. No automatic promotion from PCB data."""
from collections import Counter
from ...ledger.working import ROOT,D,check,digest,base,current,load,put,utc


def revisit(rows):
    diagnostics=load(D/'repair/diagnostic.json')
    records={}
    counts=Counter()
    for r in rows:
        if r['wave']!='R':
            continue
        k=r['short']
        diag=diagnostics[k]
        check(diag['project_id']==r['project_id'],'repair identity')
        folder=ROOT/'config/part_details'/r['project_id']/'original'
        original=diag['sha256']['original']
        for f,sha in original.items():
            check(digest(folder/f)==sha,k+' original changed '+f)
        data=load(base(r)/'analysis/functional_blocks.yaml')
        state=current(r)
        status=state['status']
        kind=diag['evidence_kind']
        sources=[f for f in original if f.lower().endswith(('.sch','.kicad_sch'))]
        note=diag['next_action']
        if status=='complete':
            check(data['evidence'].get('placed_legacy') and sources,k+' missing reconstruction')
            note='Verified legacy symbol locations, wires, contact sets and functional partition.'
            outcome='placed legacy'
        elif status=='non-electrical':
            check(not data['terminal_count'] and not data['blocks'] and data['observations'],k+' empty design')
            outcome='non-electrical'
            note=data['observations']
        elif not sources:
            outcome='no source schematic'
        elif kind=='library_block':
            check(len(sources)==1 and sources[0].endswith('.kicad_sch'),k+' unexpected hierarchy')
            outcome='standalone sheet without parent'
        elif kind=='legacy_missing_symbols':
            check(not any(f.lower().endswith('.lib') for f in original),k+' check symbol sources')
            outcome='legacy libraries absent'
        elif kind=='legacy_cache':
            check(any(f.lower().endswith('.lib') for f in original),k+' cache missing')
            outcome='unresolved legacy contact conflicts'
        else:
            raise ValueError(k+' revisit new source evidence')
        counts[outcome]+=1
        records[k]=dict(project_id=r['project_id'],manifest=digest(folder/'source_manifest.yaml'),
            original_files=len(original),status=status,source_sheets=sources,reason=outcome,action=note)
    check(set(records)==set(diagnostics),'repair queue mismatch')
    put(D/'reconciliation/repairs.json',dict(checked=utc(),counts=dict(counts),boards=records))
    return dict(counts)


if __name__=='__main__':
    from ...ledger.working import inventory
    print(revisit(inventory()[0]))
