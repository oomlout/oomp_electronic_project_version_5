"""Verify the four zero-pin label repairs separately from the unmodified parent."""
from ...ledger.working import ROOT,D,read,load,put,digest,check
from ..working import recover
from boards.ingestion.legacy.export.working import inspect
import re


def main():
    k='6d3a76'
    scratch=ROOT/'data_not_in_git/blocks_review/repair_6d3a76'
    diag=load(D/'repair/diagnostic.json')[k]
    receipt=load(scratch/'export/receipt.json')
    meta=read(scratch/'derived/source_manifest.yaml')
    parent=ROOT/meta['parent_manifest']
    check(digest(parent)==meta['parent_manifest_sha256']==diag['comparison']['parent_manifest_sha256'],'parent manifest')
    check(diag['comparison']['parent_sheet_and_project_identical'] and diag['comparison']['parent_pcb_identical'],'parent difference')
    check(digest(scratch/'derived/source_manifest.yaml')==receipt['manifest_sha256'],'derived manifest')
    commit=diag['comparison']['parent_commit']
    inspect(scratch/'derived',expected_commit=commit)
    cache=next(parent.parent.glob('*-cache.lib')).read_text(encoding='utf-8-sig')
    rows=read(parent)['files']
    dest=D/'repair/exports'/k
    manifest=dest/'derived/source_manifest.yaml'
    changes=0
    for r in rows:
        name=r['path']
        p=parent.parent/name
        check(digest(p)==r['sha256'],'parent '+name)
        orig=p.read_bytes()
        raw=(scratch/'derived'/name).read_bytes()
        if name.endswith('.sch'):
            for stamp,symbol,before,after in meta['transform']:
                cell=next(v for v in cache.split('\nDEF ') if v.lstrip('~').startswith(symbol+' ')).split('ENDDEF')[0]
                check(not re.search('^X ',cell,re.M) and before in ('LOGO?','FD?'),'pin-bearing symbol')
                block=next(v for v in orig.split(b'$Comp') if stamp.encode() in v).split(b'$EndComp')[0]
                check(block.count(before.encode())==2 and ('L '+symbol+' '+before).encode() in block,'graphic alias')
                edited=block.replace(before.encode(),after.encode())
                changes+=sum(a!=b for a,b in zip(block,edited))
                orig=orig.replace(block,edited)
        check(orig==raw,'unrelated byte changes '+name)
        put(manifest.parent/name,raw)
    check(changes==8,'label changes')
    put(manifest,(scratch/'derived/source_manifest.yaml').read_bytes())
    for file in ['receipt.json',*receipt['outputs']]:
        put(dest/file,(scratch/'export'/file).read_bytes())
    meta=load(scratch/'comparison.json')
    derived=diag.copy()
    derived['comparison']=dict(diag['comparison'],parent_manifest=manifest.relative_to(ROOT).as_posix(),
                               parent_manifest_sha256=digest(manifest))
    result=recover(k,derived)
    check(result['matches'] and result['terminals']==72 and result['groups']==20,'derived nets')
    results=load(D/'repair/recovery.json')
    result.update(derived=True,original_failure='Repeated or multi-unit reference: LOGO?',
                  historical_manifest_sha256=digest(parent),graphics_aliases=meta['timestamp_aliases'])
    results[k]=result
    put(D/'repair/recovery.json',results)
    print('Verified eight byte changes and all 72 terminals on',k)


if __name__=='__main__':
    main()
