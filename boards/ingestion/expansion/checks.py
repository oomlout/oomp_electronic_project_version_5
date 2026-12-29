"""Review individual local assets against the pinned design and published membership."""
from collections import Counter
from pathlib import Path
import json,subprocess
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

from PIL import Image
from project_config import ROOT
from boards.board_atlas.categories.working import definitions,collect
from boards.board_atlas.categories.graphics import plate
from boards.board_atlas.categories.roles import role
from boards.functional_blocks.catalogue.ledger.working import put
from boards.functional_blocks.squares.readmes import marked
from boards.functional_blocks.examples.working import lookup,canonical
from boards.functional_blocks.patterns.classification.working import membership
from boards.verification.working import inspect_board,verify_pdfs
from kicad_agents.kicad_cli import find_kicad_cli
from kicad_agents.kicad_validation_agent import pcb_invariants
from kicad_agents import kicad_sexpr as sx


def check(assertion, message):
    if not assertion:
        raise ValueError(message)


def describe(board,doc,view):
    n=board/'oomp_normalized'
    media=n/'presentation'
    tree=definitions()
    items=collect(doc,view,doc['title'])
    for path,rows in items.items():
        svg=role(path,tree[path]) if path.startswith("component_role/") else plate(path,tree[path],doc,doc['title'],rows)
        put(media/'classifications'/(path.replace('/','_')+'.svg'),svg)
    put(n/'analysis/classifications.json',items)
    put(board/'README.md',board_readme(board,doc,items))
    check((board/'README_AI.md').is_file(),"Missing AI notes")
    return items


def reviewed_credit(manifest, original):
    """Display a specific credit only when it agrees with the pinned notice."""
    repo = manifest['upstream_repository'].removesuffix('.git').lower()
    if not repo.startswith(('https://github.com/watterott/', 'https://github.com/freetronics/')):
        return ''
    from boards.definitions.sources.working import checksum
    notices = []
    for row in manifest['files']:
        name = row['path']
        if name.startswith('upstream/'):
            path = original/name
            check(checksum(path) == row['sha256'], 'Changed attribution evidence '+name)
            notices.append(path.read_text(encoding='utf-8-sig',errors='replace'))
    text = '\n'.join(notices)
    watterott = '* Open-Source and released under the [Creative Commons Attribution Share-Alike License](https://creativecommons.org/licenses/by-sa/4.0/).'
    if (repo.startswith('https://github.com/watterott/') and len(notices)==1
            and watterott in text.splitlines()):
        return 'Watterott electronic · Design and adaptation under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).'
    if repo == 'https://github.com/freetronics/kitten' and manifest['upstream_commit']=='a1b4b43b29c317db4e3cbd6d460b3b3d5dd29d35':
        check(all(s in text for s in ['Copyright 2010-2013 Freetronics Pty Ltd','Jonathan Oxer','Marc',
              'Alexander','creativecommons.org/licenses/by-sa/3.0/','Creative Commons Attribution-ShareAlike 3.0 License']), 'Check KitTen notice')
        return ('KitTen by Jonathan Oxer and Marc Alexander · © 2010–2013 Freetronics Pty Ltd. '
                'Design and adaptation under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). '
                'The KiCad conversion checks the SPI clock label at IC1 pin 19 against the Eagle design.')
    if 'Licensed under the TAPR Open Hardware License' in text and 'Creative Commons Attribution-ShareAlike 3.0 License' in text:
        return 'Review required. The README names TAPR OHL but the included licence file names CC BY-SA 3.0.'
    return ''


def board_readme(board,doc,items,section=None):
    from urllib.parse import quote
    n=board/'oomp_normalized'
    tree=definitions()
    entry=board/'README.md'
    from boards.definitions.working import read
    cfg=ROOT/'config/part_details'/board.name
    meta=read(cfg/'working.yaml')
    manifest=read(cfg/'original/source_manifest.yaml')
    original=entry.read_text(encoding='utf8')
    first,sep,rest=original.partition('\n')
    if first=='# '+manifest['upstream_design'] and meta.get('project_board_name'):
        original='# '+meta['project_board_name']+sep+rest
    models=json.loads((n/'oomp/model_references.json').read_bytes())['counts']
    pattern=doc['board_pattern']
    links='[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)'
    lines=['## Inside the board','',f'[{pattern}](../{pattern}/README.md)','',
           '[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)',
           '',links,'',
           '| Function | Circuit | References |','|---|---|---|']
    for b in doc['blocks']:
        bid=b['id']
        name='_'.join(canonical(b['design_path']))
        check(lookup()[b['part_id']].split('/')[0]==name,'Unregistered circuit')
        refs=', '.join([b['primary'],*b['supporting']])
        lines.append(f"| [{b['label']}](oomp_normalized/presentation/modules/{bid}.svg) | [{name}](../{name}/README.md) | {refs} |")
    if section is not None:
        from boards.functional_blocks.squares.readmes import safe
        diagrams=' · '.join('[{}]({})'.format(safe(b['label']),'oomp_normalized/presentation/modules/'+b['id']+'.svg') for b in doc['blocks'])
        lines=[section.strip(),'','### Circuit diagrams','',diagrams,'',links]
    if items:
        lines.extend(['',' · '.join(f"[{tree[path]['name']}](oomp_normalized/presentation/classifications/{path.replace('/','_')}.svg)" for path in sorted(items))])
    if doc['issues']:
        lines.extend(['','**Review required.** '+doc['review_required']])
    if doc.get('conversion_warnings'):
        lines.extend(['','**Legacy conversion notes**','',*['- '+t for t in doc['conversion_warnings']]])
    change=manifest['upstream_commit']
    source=manifest['upstream_repository'].removesuffix('.git')
    manifest_link=f"../../config/part_details/{board.name}/original/source_manifest.yaml"
    lines.extend(['',f"[Source at {change[:10]}]({source}/tree/{change}) · [Source manifest]({manifest_link}) · [CAD validation](oomp_normalized/oomp/validation.json)",
        '',f"Model registration found {models['placed']} placements, {models['missing_model']} missing models and {models['placement_review']} placements to review. {models['unmatched']} footprints remain unmatched."])
    notices=[f['path'] for f in manifest['files'] if f['path'].startswith('upstream/')]
    links=' · '.join(f"[{Path(p).name}](../../config/part_details/{board.name}/original/{quote(p)})" for p in notices)
    lines.extend(['',f"Original design from [{source.split('github.com/')[-1]}]({source}). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.",'',links])
    if not notices:
        lines[-3]=lines[-3].replace('The pinned originals and upstream notices are preserved.', 'Original CAD is preserved. No separate upstream notice was found in the design directory or its ancestors.')
    intake=meta.get('hardware_intake',{})
    if intake.get('restriction_flags'):
        lines.extend(['','The upstream notices include possible use restrictions. Check the terms for the hardware before redistribution.'])
    credit=reviewed_credit(manifest,cfg/'original')
    if credit:lines.extend(['',credit])
    if manifest.get('historical_cache'):
        historical=manifest['historical_cache']
        row=next(m for m in manifest['files'] if m['path']=='working-cache.lib')
        check(historical['sha256']==row['sha256'] and '/'+historical['commit']+'/' in row['source_url'],'Historical cache drift')
        lines.extend(['',f"KiCad symbol cache recovered from [commit {historical['commit'][:10]}]({row['source_url']}). PCB, schematic and project files match byte for byte."])
    if meta.get('hardware_evidence'):
        from boards.definitions.sources.working import checksum
        e=meta['hardware_evidence']
        row=next(m for m in manifest['files'] if m['path']==e['source'])
        check(e['commit']==manifest['upstream_commit'] and row['source_url']==e['url']
              and checksum(cfg/'original'/row['path'])==row['sha256']==e['sha256'],'Hardware evidence drift')
        lines.extend(['',f"Hardware notice · [{e['licence']}](../../config/part_details/{board.name}/original/{quote(e['source'])}#L{e['line']}) · {e['scope']}"])
    return marked(original,'\n'.join(lines))


def check_module_links(board):
    import re
    from urllib.parse import unquote
    from boards.functional_blocks.squares.readmes import START,END
    text=(board/'README.md').read_text('utf8')
    check(text.count(START)==text.count(END)==1,'Module section '+board.name)
    body=text.split(START,1)[1].split(END,1)[0]
    found=0
    for href in re.findall(r'\]\(([^)]+)\)',body):
        if href.startswith('https://'):continue
        if href.startswith('#'):
            check(any(attr+'="'+href[1:]+'"' in body for attr in ('id','name')),'Missing anchor '+href)
            continue
        target=(board/unquote(href.split('#')[0])).resolve()
        check(target.is_relative_to(ROOT) and target.is_file(),str(target))
        found+=1
    check(found>=6,'Missing module links '+board.name)
    return found


def verify_sheets(norm, report):
    """Compare linked sheets to the actual source tree, independently of the workbook."""
    from kicad_agents.project_git_action import project_roots,referenced_sheets
    from kicad_agents.kicad_validation_agent import netlist_snapshot
    import shutil
    origin=norm/'original_converted'
    linked=norm/'oomp'
    corrected,roots=project_roots(origin/'working.kicad_sch')
    _,targets=project_roots(linked/'working.kicad_sch')
    check([p.relative_to(origin.resolve()) for p in roots]==[p.relative_to(linked.resolve()) for p in targets],
          'Top-level schematic mismatch')
    expected={p.relative_to(origin.resolve()) for p in referenced_sheets(origin/'working.kicad_sch')}
    expected.add(Path('working.kicad_sch'))
    check(expected=={p.relative_to(linked) for p in linked.rglob('*.kicad_sch')},'Incomplete linked schematic set')
    if len(roots)<2 and corrected is None:return
    with TemporaryDirectory(prefix='oompsheets-') as tmp:
        snapshots=[]
        for name,source in [('source',origin),('linked',linked)]:
            dest=Path(tmp)/name
            for rel in [*expected,Path('working.kicad_pro')]:
                (dest/rel).parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(source/rel,dest/rel)
            net=dest/'export.xml'
            subprocess.run([str(find_kicad_cli()),'sch','export','netlist','--format','kicadxml',
                            '--output',str(net),str(dest/'working.kicad_sch')],capture_output=True,
                           check=True,timeout=180,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
            snapshots.append(netlist_snapshot(net))
        check(snapshots[0]==snapshots[1],'Source project and linked project differ')
        check(len(snapshots[0][0])==report['netlist_components'] and len(snapshots[0][1])==report['netlist_nets'],
              'CLI export coverage differs from linked validation')


def audit(v,*,live=False):
    key=v["proposed_id"]
    board=ROOT/"parts"/key
    n=board/"oomp_normalized"
    media=n/"presentation"
    out=n/"oomp"
    def load(file):
        return json.loads(file.read_bytes())
    source=ROOT/'config/part_details'/key
    row=inspect_board(source/'working.yaml')
    verify_pdfs(row)
    if row['status']!='ready':
        raise ValueError(row)
    doc=load(n/"analysis/functional_blocks.yaml")
    view=load(n/"analysis/circuits.json")
    check(doc['pattern_path']==view['pattern']==membership()[doc['short']],"Pattern membership")
    ids=[b['id'] for b in doc['blocks']]
    check(Counter(ids)==Counter(i for g in view['groups'] for i in g['ids']),"Square membership")
    terminals=[(r,p['unit'],p['pin']) for r,c in doc['components'].items() for p in c['pins']]
    check(len(set(terminals))==len(terminals)==doc["terminal_count"],"Terminal identity")
    check(all(p['leaf'].split('/')[0] in ids for c in doc['components'].values() for p in c['pins']),"Missing leaf")
    if live:
        items=load(n/'analysis/classifications.json')
        check(items==json.loads(json.dumps(collect(doc,view,doc['title']))),'Classification mismatch')
        check_module_links(board)
        check((board/'README_AI.md').stat().st_size>100,'AI documentation')
    else:
        items=describe(board,doc,view)
    for name in ['board_explorer.html','ibom.html','functional_blocks.html','functional_blocks.pdf','board_reference.pdf','contact_sheet.pdf']:
        check((media/name).stat().st_size>512,name)
    for name in ['module_square.svg','pattern.svg',*['modules/'+i+'.svg' for i in ids],
            *['classifications/'+p.replace('/','_')+'.svg' for p in items]]:
        svg=ET.parse(media/name).getroot()
        check(len(svg)>1 and svg.tag.endswith('svg'),name)
    for name in ['functional_blocks.png','images/dimensions_a4.png','images/pinout.png','data/generated_data/src/board.png']:
        with Image.open(media/name) as pic:
            lo,hi=pic.convert('L').getextrema()
            check(hi-lo>5,name)
    valid=load(out/'validation.json')
    check(valid['status']=='passed' and valid.get('netlist_components',0)>0,"Netlist comparison")
    verify_sheets(n,valid)
    report=load(out/'conversion_report.json')
    pcb_invariants(n/'original_converted/working.kicad_pcb',out/'working.kicad_pcb',report)
    counts=load(media/'part_counts.json')
    check(len(report['footprints'])==counts['pcb_footprint_count'] and bool(report['footprints']),"Incomplete footprint inventory")
    linked={p['reference']:p['oomp_id'] for p in report['footprints'] if p.get('linked_uuid')}
    matches=load(out/'matches.json')['references']
    expected={r:p['oomp_id'] for r,p in matches.items() if p.get('accepted') and p['status']=='matched'}
    check(all(expected.get(r)==part for r,part in linked.items()),"Unapproved reference link")
    check(all(p.get('linked_uuid') for p in report['footprints'] if p.get('reference') in expected),"Missing footprint evidence")
    with TemporaryDirectory(prefix='verify-') as work:
        target=Path(work)/'positions.txt'
        subprocess.run([str(find_kicad_cli()),'pcb','export','pos','--output',str(target),str(out/'working.kicad_pcb')],
            cwd=work,check=True,capture_output=True,timeout=60,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
        check(target.is_file() and target.stat().st_size,"KiCad positions")
    models=load(out/'model_references.json')
    check(models['board_sha256']==load(out/'matches.json')['pcb_sha256'],"Placement inputs")
    check(load(board/'data_not_in_git/published_sha256.json').get('render_pending'),"Not queued")
    check(not (media/'images/pcb_studio.png').exists(),"Unexpected studio image in staging")
    result=dict(board=key,pattern=doc['board_pattern'],modules=len(ids),nested=sum(len(b.get('nested',[])) for b in doc['blocks']),
                terminals=len(terminals),links=len(linked),classifications=len(items),issues=doc['issues'],
                models=models['counts'],review=doc['review_status'])
    if not live:put(ROOT/'expansion/checks'/(v['key']+'.json'),result)
    return result


if __name__=='__main__':
    import sys
    from .inventory import all_rows,receipt
    for row in all_rows():
        if row['key'] not in sys.argv[1:] and (len(sys.argv)>1 or row['batch']!=1):continue
        v=receipt(row)
        result=audit(v)
        print(v['key'],result['review'],result['links'],result['modules'],result['classifications'],flush=True)

