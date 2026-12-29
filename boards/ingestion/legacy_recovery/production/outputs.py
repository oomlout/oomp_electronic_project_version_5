"""Validate matched boards, prepare linked CAD, reference pages and offline MCP views."""
from boards.ingestion.collect.catalogue import CONFIG, ROOT, checksum, load, read, require, short
from boards.ingestion.collect.transfer import authored
from boards.build.working import build
from boards.verification.working import inspect_board,verify_pdfs
from boards.functional_blocks.catalogue.intake.working import inspect
from boards.functional_blocks.catalogue.partition.working import partition
from mcp_server.generate.working import build as generate,build_schematic
from mcp_server.schematic.verification.working import audit
from mcp_server.verification.working import verify as verify_layers
from kicad_agents.work_queue import activity
from .intake import RUN,put,sha
import traceback


def finish(row,receipt,*,proposals=True):
    k=row['id']
    cfg=ROOT/CONFIG/k
    board=ROOT/'parts'/k
    n=board/'oomp_normalized'
    require(sha(authored(cfg))==row['authored'] and checksum(cfg/'original/source_manifest.yaml')==row['manifest'],'Edited source definition')
    require(checksum(n/'oomp/matches.json')==receipt['matches'],'Saved matches changed')
    result=build(ROOT,k)
    require(result in ('ready','current'),'Reference status '+result)
    require(checksum(n/'oomp/matches.json')==receipt['matches'],'Match drift during output build')
    require(load(n/'oomp/validation.json')['status']=='passed','Linked CAD validation')
    require(load(board/'data_not_in_git/published_sha256.json').get('render_pending'),'Missing future render request')
    report=dict(validation=checksum(n/'oomp/validation.json'),models=load(n/'oomp/model_references.json')['counts'],
                pending=True,issues=[])
    def attempt(label,fn):
        try:
            with activity('Checking '+label, indent=4):
                report[label]=fn()
        except Exception as exc:
            report['issues'].append(label+' '+str(exc)[:256])
            traceback.print_exc()
    def docs():
        item=inspect_board(cfg/'working.yaml')
        require(item['status']=='ready','Reference files not ready')
        verify_pdfs(item)
        for f in ('README.md','README_AI.md'):
            require((board/f).stat().st_size>100,'Empty '+f)
        return True
    def pcb():
        layers=generate((k,['all'],False))
        require(layers['status']=='ok',str(layers.get('error')))
        _,views,empty,_=verify_layers(k,['all'])
        return dict(views=len(views),empty=list(empty))
    def sheet():
        sheets=build_schematic((k,False))
        require(sheets['status']=='ok' and audit(k) is not None,'Schematic check '+str(sheets)[:250])
        return True
    def modules():
        data=read(cfg/'working.yaml')
        title=data.get('project_name') or row['repo'].split('/')[1]
        r=dict(project_id=k,owner=data['project_github_user'],title=title,short=short(k),wave='Next',
            batch='N%03d'%data['catalogue_expansion']['batch'],source='kicad',routing_hints='',survey_tags='')
        doc=partition(r,inspect(r),{})
        put(RUN/'proposals'/(row['key']+'.json'),doc)
        return dict(terminals=doc['terminal_count'],issues=doc['issues'],blocks=len(doc['blocks']))
    for label,fn in [('reference',docs),('pcb',pcb),('schematic',sheet),('modules',modules)]:
        if label=='modules' and not proposals:continue
        attempt(label,fn)
    return report
