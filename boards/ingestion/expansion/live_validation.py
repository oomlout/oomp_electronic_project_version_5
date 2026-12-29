"""Independent checks for a registered group after its live no-render build."""
import json,os
from contextlib import contextmanager
from pathlib import Path
from project_config import ROOT
from boards.definitions.working import read,identifier
from boards.definitions.sources.working import checksum
from boards.ingestion.sources.working import verify
from boards.build.catalogue.working import inventory
from boards.build.render_queue.working import partition, expansion_only
from boards.functional_blocks.examples.working import lookup
from boards.functional_blocks.mcp.working import catalogue,search
from boards.functional_blocks.circuits.working import published
from mcp_server.functions.get_board_blocks.working import working
from mcp_server.catalog import working as mcp
from mcp_server.schematic.verification.working import audit as schematic
from mcp_server.verification.working import verify as layers
from .checks import check,audit
from xml.etree import ElementTree as ET


@contextmanager
def validation_cli(source):
    """Validate each project with the corresponding conversion toolchain."""
    previous=os.environ.get('KICAD_CLI')
    selected=os.environ.get('KICAD_IMPORT_CLI' if source['format']=='eagle' else 'KICAD_STABLE_CLI')
    if selected:os.environ['KICAD_CLI']=selected
    try:yield
    finally:
        if previous is None:os.environ.pop('KICAD_CLI',None)
        else:os.environ['KICAD_CLI']=previous


def check_one(row,summary,circuits):
    k=row['id']
    short=row['short']
    check(summary['short']==short and summary['project_id']==k and summary['wave']=='Next','Wrong project')
    check(summary['status']=='proposed','Live analysis needs review')
    cfg=ROOT/'config/part_details'/k
    board=ROOT/'parts'/k
    n=board/'oomp_normalized'
    meta=read(cfg/'working.yaml')
    source=read(cfg/'original/source_manifest.yaml')
    check(identifier(meta)==k and meta['catalogue_expansion']['key']==row['key'],'Receipt mismatch')
    check(meta['project_git_ref']==source['upstream_commit']==row['revision'],'Changed revision')
    check(meta['project_github_url'].lower().rstrip('/')=='https://github.com/'+row['repository'].lower(),'Wrong repository')
    for directory in (cfg/'original',n/'original'):verify(directory,source)
    info=read(board/'working.yaml')
    check(info['id']==k and all(info.get(name)==value for name,value in meta.items()),'Published metadata mismatch')
    docfile=n/'analysis/functional_blocks.yaml'
    doc=json.loads(docfile.read_bytes())
    check(summary['analysis_sha256']==checksum(docfile),'Unindexed analysis')
    check(not doc['issues'] and doc['terminal_count']==row['terminals']==int(summary['terminals']),'Check terminal count')
    check(len(doc['blocks'])==int(summary['blocks']) and doc['blocks'],'Missing modules')
    text=(board/'README.md').read_text(encoding='utf8')
    check(row['revision'] in text and row['repository'].lower() in text.lower() and 'model_references.json' in text,'Source or model links lost')
    for f,h in row['notices'].items():
        check(f.startswith('upstream/') and Path(f).name in text and checksum(cfg/'original'/f)==h,'Notice '+f)
    check(doc['pattern_path']==circuits[short]['pattern'],'Pattern disagreement')
    for path in [circuits[short]['pattern_example'],*[lookup()[b['part_id']] for b in doc['blocks']]]:
        example=ROOT/'parts'/path
        check((example/'README.md').is_file() and (example/'working.yaml').is_file(),'Missing example '+path)
        ET.parse(example/'circuit.svg' if path.startswith('functional_block_') else example.parents[1]/'pattern.svg')
    pending,_=partition([board])
    check(expansion_only(ROOT,pending)==[board],'Missing future render request')
    layers(k,['all'])
    check(schematic(k) is not None,'Missing schematic')
    check(mcp.resolve(short)['id']==k and catalogue()[0][short]['project']==k,'MCP identity mismatch')
    check(k in json.dumps(search(short,'board','',[],'','','',0,5)),'MCP search mismatch')
    for block in doc['blocks']:
        result=working(short,block=block['id'],view='terminals')
        check(short in json.dumps(result) and block['id'] in json.dumps(result),'Missing terminals')
    with validation_cli(source):
        result=audit(dict(proposed_id=k,key=row['key']),live=True)
    check(not result['models']['placement_review'] and not result['models']['missing_model'],'Model review')
    return dict(id=k,key=row['key'],short=short,check=result,analysis=checksum(docfile),
                readme=checksum(board/'README.md'),manifest=checksum(cfg/'original/source_manifest.yaml'),
                validation=checksum(n/'oomp/validation.json'),matches=checksum(n/'oomp/matches.json'))


def verify_group(rows):
    summary={r['project_id']:r for r in inventory(ROOT)}
    circuits=published()
    return [check_one(r,summary[r['id']],circuits) for r in rows]


if __name__=='__main__':
    import sys
    request=json.load(sys.stdin)
    print(json.dumps(verify_group(request['boards']),ensure_ascii=True))

