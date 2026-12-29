"""Public CAD is sufficient for local intake. Preserve scope evidence separately."""
from pathlib import PurePosixPath as P
from urllib.parse import quote
import re

SCOPE_HOLDS=frozenset({
    'No upstream notices in design ancestry',
    'Review missing or multiple licence signals',
    'Check scope of software licence for board files',
    'Licence restrictions need review',
    'Hardware licence scope or associated licence document needs review',
})

def provenance(v,manifest,notices):
    repo,rev=v['repository'],v['revision_sha']
    if not re.fullmatch(r'[\w.-]+/[\w.-]+',repo) or not re.fullmatch('[0-9a-f]{40}',rev):
        raise ValueError('Public CAD needs a pinned GitHub repository')
    stem=P(manifest['upstream_design'])
    if (stem.is_absolute() or '..' in stem.parts or str(stem)!=manifest['upstream_design']
        or manifest['upstream_commit']!=rev or P(v['path']).with_suffix('')!=stem):
        raise ValueError('Public CAD pin mismatch')
    files={e['path']:e for e in manifest['files']}
    if len(files)!=len(manifest['files']):raise ValueError('Duplicate manifest path')
    exts=('.brd','.sch') if manifest['format']=='eagle' else ('.kicad_pcb','.sch' if manifest.get('legacy_sheet') else '.kicad_sch')
    links={}
    for ext in exts:
        name='working'+ext
        entry=files[name]
        url=f'https://raw.githubusercontent.com/{repo}/{rev}/'+quote(str(stem)+ext)
        if entry['source_url']!=url or not re.fullmatch('[a-f0-9]{64}',entry['sha256']):
            raise ValueError('Unexpected public CAD provenance '+name)
        links[name]=entry['sha256']
    if {e['file']:e['sha256'] for e in notices}!={n:f['sha256']for n,f in files.items() if n.startswith('upstream/')}:
        raise ValueError('Unrecorded upstream notice')
    return dict(basis='public GitHub CAD',commit=rev,files=links,
        restriction_flags=[e['file'] for e in notices if e['restricted']],
        notices=len(notices),licence_inferred=False)

def decision(prior,error,conflicts):
    if conflicts:return 'Check duplicate, revision family or ID conflict'
    if prior=='hold' and error not in SCOPE_HOLDS:return error or 'Unspecified prior hold'
    return ''

