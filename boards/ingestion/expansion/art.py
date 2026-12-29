"""Refresh project squares and pattern and function previews from inspected memberships."""
from collections import defaultdict
from pathlib import Path
from hashlib import md5
import json
from project_config import ROOT
from boards.definitions.working import read
from boards.functional_blocks.catalogue.intake.working import inspect
from boards.functional_blocks.catalogue.ledger.working import current, put,packet
from boards.functional_blocks.catalogue.partition.working import partition
from boards.functional_blocks.catalogue.registry.working import allocate,registry
from boards.functional_blocks.catalogue.publication.working import generate
from boards.functional_blocks.examples.working import canonical,lookup,numbered,NUMBERS,encode
from boards.functional_blocks.squares.working import read_board
from boards.functional_blocks.circuits.working import project
from boards.functional_blocks.circuits.diagram import board_svg,example_svg
from boards.functional_blocks.summary_preview.working import pattern_svg


def legacy_messages(lines):
    """Allow only the two recognized KiCad fill diagnostics. Keep every raw warning."""
    import re
    allowed={'Warning: Legacy zone fill strategy is not supported anymore.',
             'Zone fills will be converted on best-effort basis.'}
    return bool(lines) and all(re.sub(r'^\d\d:\d\d:\d\d: ','',s) in allowed for s in lines)


def legacy_note(doc,message,advisory):
    if advisory:
        doc.setdefault('conversion_warnings',[]).append(message)
    else:
        doc['issues'].append(message)
    doc['review_required']+=' '+message


def build(v):
    k=v["proposed_id"]
    cfg=read(ROOT/"config/part_details"/k/"working.yaml")
    short=md5(k.encode(),usedforsecurity=False).hexdigest()[:6]
    row=dict(project_id=k,owner=cfg['project_github_user'],title=v['project'],short=short,
             wave="Next",batch="N%03d"%v['batch'],source=cfg["source"]["format"],routing_hints="",survey_tags="")
    from .classify import prepare_profile
    profile=prepare_profile(v)
    doc=partition(row,inspect(row),profile.get('decision',{}))
    if profile.get('derivation'):
        doc['membership_method']='machine'
    legacy=ROOT/'parts'/k/'oomp_normalized/original_converted/legacy_upgrade.json'
    if legacy.exists():
        from boards.definitions.sources.working import checksum
        conversion=json.loads(legacy.read_bytes())
        if conversion['pcb_sha256']!=checksum(legacy.with_name('working.kicad_pcb')):raise ValueError('Stale format upgrade')
        doc['evidence']['legacy_board_upgrade']=conversion
        if conversion['warnings']:
            issue='KiCad reported a board format conversion warning. Check the original zone fills before manufacture.'
            approved=legacy_messages(conversion['warnings'])
            if not approved:issue='Review unexpected KiCad conversion diagnostics in legacy_upgrade.json.'
            legacy_note(doc,issue,approved)
    translation=legacy.with_name('legacy_sheet.json')
    if translation.is_file():
        from boards.definitions.sources.working import checksum
        report=json.loads(translation.read_bytes())
        for name in ['working.kicad_sch','working.kicad_pro']:
            if checksum(translation.with_name(name))!=report[name]:raise ValueError('Stale schematic translation')
        doc['evidence']['legacy_sheet']=report
        message=report['review']
        approved=(message=='Cache-based schematic translation. Review legacy project settings and text positioning.'
                  and report.get('connected_pins',0)>0 and report.get('nets',0)>0
                  and len(report.get('membership_sha256',''))==64)
        legacy_note(doc,message,approved)
    doc['preserve_roles']=True
    allocate(doc)
    paths={g['part_id']:g['design_path'] for g in doc['blocks']}
    prior=lookup()
    paths.update({r['part']:r["path"] for r in registry().values() if r['part'] in prior and
                  not r['part'].startswith(prior[r['part']].split('/')[0]+'_')})
    numbers=numbered(paths,prior)
    put(NUMBERS,encode(numbers))
    lookup.cache_clear()
    state=current(row)
    generate(row,doc,state)
    data=read_board(row)
    view=project(doc,data)
    path=ROOT/"parts"/k/"oomp_normalized"
    put(path/"presentation/module_square.svg",board_svg(doc,view,doc['pattern_path'],doc['review_status']))
    put(path/"analysis/circuits.json",view)
    for block in doc['blocks']:
        bid=block['id']
        address=numbers[block['part_id']]
        image=example_svg(canonical(block['design_path']),view['names'][bid],view['support'].get(bid,[]))
        put(path/'presentation/modules'/(bid+'.svg'),image)
    print(short,doc['board_pattern'],len(doc['blocks']),doc['terminal_count'],doc['review_status'],flush=True)
    return path,view


def run(batch=1,only=None):
    groups=defaultdict(list)
    from .inventory import all_rows,receipt,D
    for row in all_rows():
        if row['batch']!=batch or (only and row['key'] not in only):continue
        v=receipt(row)
        if not v.get('proposed_id') or not (D/'proposals'/(v['key']+'.json')).exists():continue
        path,c=build(v)
        groups[tuple(c['pattern'])].append((path,c))
    for pattern, boards in groups.items():
        title=" · ".join(p.replace('_',' ').title() for p in pattern[1:])
        svg=pattern_svg('_'.join(pattern),title,[c for _,c in boards])
        for path,_ in boards:
            put(path/'presentation/pattern.svg',svg)


if __name__=='__main__':
    import sys
    run(int(sys.argv[1]) if len(sys.argv)>1 else 1,sys.argv[2:])

