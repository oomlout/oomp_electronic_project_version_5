"""Amend provisional circuit groupings while preserving every previous receipt."""
from pathlib import Path
from .cycle import D,ROOT,clock,status,event,write_log,signature,queue_lock,put,json,read
from .art import run
from .checks import audit
from .storage import measure
from boards.definitions.working import save
from boards.definitions.sources.working import checksum


def regroup(v,spec=None):
    key=v['key']
    with queue_lock(D):
        old=status(v)
        if old['status'] not in ('partial','verified locally','review') or old.get('integrated'):
            raise ValueError('Review registered state')
        path=ROOT/'config/part_details'/v['proposed_id']
        cfg=read(path/'working.yaml')
        manifest=read(path/'original/source_manifest.yaml')
        if (cfg['catalogue_expansion']['key']!=key or manifest['upstream_commit']!=v['revision_sha']):
            raise ValueError('Source mismatch')
        proof=D/'proof'/(key+'.json')
        authored=path/'functional_blocks.yaml'
        if proof.exists():
            prior=json.loads(proof.read_bytes())
            if signature(v)!=prior['files']:raise ValueError('External edit or interrupted refresh')
            backup=D/'amendments'/key/checksum(proof)
            put(backup/proof.name,proof.read_bytes())
            put(backup/authored.name,authored.read_bytes())
        if spec:
            previous=read(authored)
            if previous.get('derivation',{}).get('source_key')!=key or previous['pattern']!=spec['pattern']:
                raise ValueError('Only machine proposals with identical pattern can be replaced')
            save(authored,spec)
        write_log('batch_events.jsonl',dict(key=key,stage='review amendment'))
        run(v['batch'],[key])
        checked=audit(v)
        board=ROOT/'parts'/v['proposed_id']
        media=board/'oomp_normalized/presentation'
        if proof.exists():
            valid={'modules':{b['id']+'.svg' for b in json.loads((board/'oomp_normalized/analysis/functional_blocks.yaml').read_bytes())['blocks']},
                   'classifications':{k.replace('/','_')+'.svg' for k in json.loads((board/'oomp_normalized/analysis/classifications.json').read_bytes())}}
            for folder,names in valid.items():
                for f in (media/folder).glob('*.svg'):
                    if f.name not in names:
                        if f.resolve()!=f or prior['files'].get(f.relative_to(ROOT).as_posix())!=checksum(f):
                            raise ValueError('Foreign asset '+str(f))
                        dest=backup/folder/f.name
                        dest.parent.mkdir(exist_ok=True,parents=True)
                        if dest.exists():raise ValueError('Archive conflict')
                        f.rename(dest)
        space=measure(v)
        put(proof,dict(verified=clock(),files=signature(v),check=checked,storage=space))
        fields={k:old[k] for k in ('short','reference','views','empty','components','models','terminals','seconds') if k in old}
        fields.update(blocks=checked['modules'],issues=checked['issues'],nested=checked['nested'],pattern=checked['pattern'])
        if checked['issues']:fields['error']=' | '.join(checked['issues'])[:500]
        event(v,'partial' if checked['issues'] else 'verified locally',**fields)
        return checked

