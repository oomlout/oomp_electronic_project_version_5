"""Rebuild circuit analyses from per-board profiles after the normal CAD stages."""
from collections import Counter
from hashlib import md5,sha256
from pathlib import Path
import csv,io,json
from boards.definitions.working import read,identifier
from boards.definitions.sources.working import checksum
from boards.ingestion.sources.working import verify
from boards.functional_blocks.catalogue.ledger.working import put
from boards.functional_blocks.catalogue.publication.working import search_rows
from boards.functional_blocks.patterns.classification.working import membership
from kicad_agents.work_queue import queue_lock
from project_config import ROOT

CAT=ROOT/'report/functional_blocks/harvest/catalogue'
SUMMARY=CAT/'reconciliation/boards.csv'
SEARCH=CAT/'search.json'
CACHE=ROOT/'build/expanded'

def digest(paths):
    h=sha256()
    for p in sorted(paths):
        h.update(p.relative_to(ROOT).as_posix().encode()+b'\0')
        h.update(checksum(p).encode())
    return h.hexdigest()

def input_hash(cfg,n):
    return digest([cfg/'working.yaml',cfg/'functional_blocks.yaml',cfg/'original/source_manifest.yaml',
        n/'oomp/matches.json',n/'oomp/validation.json',n/'oomp/conversion_report.json',
        n/'oomp/model_references.json',*[p for p in (n/'original_converted').rglob('*') if p.is_file()],
        *[ROOT/d for d in ('boards/ingestion/expansion/art.py','boards/ingestion/expansion/checks.py',
            'boards/functional_blocks/catalogue/partition/working.py','boards/functional_blocks/catalogue/intake/working.py','boards/functional_blocks/catalogue/publication/working.py',
            'boards/functional_blocks/circuits/working.py','boards/board_atlas/categories/collect.py')],Path(__file__)])

def checked(v):
    from boards.ingestion.expansion.art import build
    from boards.ingestion.expansion.checks import describe
    from boards.functional_blocks.summary_preview.working import pattern_svg
    from mcp_server.generate.working import build as pcb,build_schematic
    from mcp_server.schematic.verification.working import audit
    from mcp_server.verification.working import verify as layers
    k=v['proposed_id']
    for result in (pcb((k,['all'],False)),build_schematic((k,False))):
        if result['status']!='ok':raise ValueError(result)
    layers(k,['all'])
    if audit(k) is None:raise ValueError('Missing schematic '+k)
    path,c=build(v)
    d=json.loads((path/'analysis/functional_blocks.yaml').read_bytes())
    pattern=c['pattern']
    title=' · '.join(p.replace('_',' ').title() for p in pattern[1:])
    put(path/'presentation/pattern.svg',pattern_svg('_'.join(pattern),title,[c]))
    describe(path.parent,d,c)
    return d

def summary(doc,n):
    counts=Counter('matched' if c.get('oomp_id') else 'candidates' if c.get('candidate_id') else 'unknown'
                   for c in doc['components'].values() if c.get('physical_bom'))
    issues=list(doc['issues'])
    checks=json.loads((n/'oomp/model_references.json').read_bytes())['counts']
    if checks['missing_model'] or checks['placement_review']:issues.append('Review missing models or placement')
    return dict(wave='Next',short=doc['short'],project_id=doc['project_id'],status='partial' if issues else 'proposed',
         blocks=len(doc['blocks']),terminals=doc['terminal_count'],matched=counts['matched'],
         candidates=counts['candidates'],unknown=counts['unknown'],headers=sum(b['category_path'].startswith('connector/header') for b in doc['blocks']),
         events=0,reason=' | '.join(issues) or doc['review_required'],analysis_sha256=checksum(n/'analysis/functional_blocks.yaml'))

def expand(cfg,assigned,prior=None):
    meta=read(cfg/'working.yaml')
    registration=meta['catalogue_expansion']
    k=identifier(meta)
    manifest=read(cfg/'original/source_manifest.yaml')
    if cfg.name!=k or meta['project_git_ref']!=manifest['upstream_commit']:raise ValueError('Revision mismatch '+k)
    verify(cfg/'original',manifest)
    s=md5(k.encode(),usedforsecurity=False).hexdigest()[:6]
    spec=read(cfg/'functional_blocks.yaml')
    if assigned.get(s)!=spec['pattern']:raise ValueError('Review pattern membership '+s)
    n=ROOT/'parts'/k/'oomp_normalized'
    verify(n/'original',manifest)
    if json.loads((n/'oomp/validation.json').read_bytes())['status']!='passed':raise ValueError('Unvalidated CAD '+s)
    source=input_hash(cfg,n)
    saved=CACHE/(k+'.json')
    old=json.loads(saved.read_bytes()) if saved.is_file() else {}
    file=n/'analysis/functional_blocks.yaml'
    if file.exists() and prior and checksum(file)!=prior['analysis_sha256'] and checksum(file)!=old.get('analysis'):
        raise ValueError('Review manual changes to '+str(file))
    if source==old.get('source') and file.exists() and checksum(file)==old.get('analysis') and all(
           (ROOT/p).is_file() and checksum(ROOT/p)==h for p,h in old['outputs'].items()):
        doc=json.loads(file.read_bytes())
    else:
        v=dict(key=registration['key'],proposed_id=k,project=spec['title'],batch=registration['batch'],
               revision_sha=manifest['upstream_commit'])
        from boards.ingestion.expansion.live_validation import validation_cli
        with validation_cli(manifest):
            doc=checked(v)
        targets=[n/'analysis/circuits.json',n/'analysis/classifications.json',n/'presentation/functional_blocks.html',
            CAT/'web'/(s+'.js'),CAT/'web'/(s+'.sheet.js'),
            *[n/'presentation/modules'/(b['id']+'.svg') for b in doc['blocks']],
            *[n/'presentation/classifications'/(name.replace('/','_')+'.svg') for name in json.loads((n/'analysis/classifications.json').read_bytes())],
            *[p for p in (n/'mcp_assets').rglob('*') if p.is_file()]]
        put(saved,dict(source=source,analysis=checksum(file),outputs={p.relative_to(ROOT).as_posix():checksum(p) for p in targets}))
    if doc['short']!=s or doc['project_id']!=k or doc['pattern_path']!=assigned[s]:raise ValueError('Identity mismatch '+k)
    return summary(doc,n),[dict(item,expansion=True) for item in search_rows(doc)]

def reconcile(rows,entries,live):
    old={row['project_id']:row for row in rows if row['wave']!='Next'}
    if len(old)!=sum(row['wave']!='Next' for row in rows):raise ValueError('Duplicate historical row')
    if len({r['project_id'] for r in rows})!=len(rows):raise ValueError('Duplicate registered board')
    history={r['project_id'] for r in rows}
    if not history<=live or not old.keys()<=live:raise ValueError('Missing existing project')
    if set(entries)!=(live-old.keys()):raise ValueError('Missing expansion record')
    for k,(r,blocks) in entries.items():
        if r['project_id']!=k or r['wave']!='Next' or any(x['project']!=k or x['board']!=r['short'] for x in blocks):
            raise ValueError('Inconsistent expansion identity')
    for r in rows:
        if r['wave']=='Next' and entries[r['project_id']][0]['short']!=r['short']:
            raise ValueError('Changed registered ID')
    result=[*old.values(),*(entries[k][0] for k in sorted(entries))]
    if len({r['short'] for r in result})!=len(result):raise ValueError('Short ID collision')
    return result

def refresh():
    with queue_lock(CACHE):
        profiles=sorted((ROOT/'config/part_details').glob('oomp_project_github_*/functional_blocks.yaml'))
        if not profiles:return
        source=csv.DictReader(io.StringIO(SUMMARY.read_text('utf-8-sig')))
        rows=list(source)
        prior={r['project_id']:r for r in rows if r['wave']=='Next'}
        assigned=membership()
        entries={}
        live={p.parent.name for p in (ROOT/'config/part_details').glob('oomp_project_github_*/working.yaml')}
        for f in profiles:
            k=f.parent.name
            if 'catalogue_expansion' in read(f.parent/'working.yaml'):
                entries[k]=expand(f.parent,assigned,prior.get(k))
        output=reconcile(rows,entries,live)
        search=[r for r in json.loads(SEARCH.read_bytes()) if r['project'] not in entries]
        for k in sorted(entries):search.extend(entries[k][1])
        if len({(r['board'],r['block']) for r in search})!=len(search):raise ValueError('Duplicate circuit occurrence')
        buf=io.StringIO()
        writer=csv.DictWriter(buf,fieldnames=source.fieldnames,lineterminator='\n')
        writer.writeheader()
        writer.writerows(output)
        put(SEARCH,search)
        put(SUMMARY,buf.getvalue())
        print(len(entries),'additional projects reconciled',flush=True)
