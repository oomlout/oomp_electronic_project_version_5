"""Refresh stale reference packages in a disposable mirror and retain the previous proof."""
from pathlib import Path
from tempfile import TemporaryDirectory
from .inventory import D,ROOT,json,put,all_rows,receipt,read
from .cycle import clock,signature,status,write_log
from .handoff import apply,replay,digest
from boards.functional_blocks.common.working import read as full
from boards.presentation.working import generate,views,fingerprint
from boards.verification.working import inspect_board,verify_pdfs
from kicad_agents.work_queue import queue_lock


def review(v):
    key=v['key']
    proof=D/'proof'/(key+'.json')
    if not proof.exists() or status(v)['status'] not in ('partial','verified locally'):return
    old=json.loads(proof.read_bytes())
    k=v['proposed_id']
    board=ROOT/'parts'/k
    cfg=ROOT/'config/part_details'/k
    config=cfg/'working.yaml'
    source=read(cfg/'original/source_manifest.yaml')
    info=full(config)
    if (info['catalogue_expansion']['key']!=key or source['upstream_commit']!=v['revision_sha']
            or old['check']['board']!=k):raise ValueError('Source disagreement')
    n=board/'oomp_normalized'
    media=n/'presentation'
    words=read(board/'working.yaml').get('bip_39_3_word_space','')
    manifest=n/'generated_reference.json'
    prior=json.loads(manifest.read_bytes())
    recipe=fingerprint(config,words,media)
    journal=D/'amendments'/key/('reference-'+recipe)
    def gate(root):
        if root!=ROOT or ROOT.name!='next_catalogue':raise ValueError('Not staged')
    if prior['signature']==recipe and (journal/'checked.json').is_file():return False
    if (journal/'changes.json').exists():
        replay(journal,ROOT,gate)
    elif prior['signature']==recipe:return False
    else:
        if signature(v)!=old['files']:raise ValueError('Review manual change '+key)
        ledger=board/'data_not_in_git/published_sha256.json'
        files=[manifest,board/'README.md',board/'README_AI.md',ledger,*[media/name for name in prior['files']]]
        before={f:digest(f) for f in files}
        with TemporaryDirectory(prefix='oomp-ref-') as tmp:
            def alt(file):return Path(tmp)/file.relative_to(ROOT)
            for f in {config,*files,board/'working.yaml',*[p for name,p in views(media)]}:
                put(alt(f),f.read_bytes())
            output=alt(board)
            if generate(output,info)!='ready' or generate(output,info)!='current':
                raise ValueError('Check second generation')
            fresh=json.loads(alt(manifest).read_bytes())
            if fresh['signature']!=recipe or set(fresh['files'])!=set(prior['files']):
                raise ValueError('Inspect changed file set')
            if any(digest(alt(media/f))!=h for f,h in fresh['files'].items()):
                raise ValueError('Bad package digest')
            entries={f.relative_to(ROOT).as_posix():(before[f],alt(f).read_bytes())
                     for f in files if digest(alt(f))!=before[f]}
            expected=dict(old['files'])
            for name in entries:
                if name in expected:expected[name]=digest(Path(tmp)/name)
            for name,h in old['files'].items():
                if name not in entries and digest(ROOT/name)!=h:raise ValueError('Concurrent change')
            entries[proof.relative_to(ROOT).as_posix()]=(digest(proof),json.dumps(dict(old,files=expected,reference_review=clock()),ensure_ascii=False).encode())
            apply(entries,ROOT,journal,gate)
    if signature(v)!=json.loads(proof.read_bytes())['files']:raise ValueError('Proof mismatch')
    row=inspect_board(config)
    verify_pdfs(row)
    if row['status']!='ready':raise ValueError(row)
    if not (journal/'checked.json').exists():
        put(journal/'checked.json',dict(utc=clock(),key=key,proof=digest(proof)))
        write_log('batch_events.jsonl',dict(stage='reference renewal',key=key,recipe=recipe))
    return True


if __name__=='__main__':
    import sys
    ranks={int(v) for v in sys.argv[1:]}
    with queue_lock(D,wait=True):
        for row in all_rows():
            if ranks and row['rank'] not in ranks:continue
            if not (D/'proof'/(row['key']+'.json')).exists():continue
            if review(receipt(row)):print(row['rank'],row['key'],'verified',flush=True)

