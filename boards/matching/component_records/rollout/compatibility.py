"""Allow the exact export-only change on a verified, migrated match.

Do not rewrite source provenance or the job ledger. Unrelated matcher changes,
changed CAD, settings, library changes or a missing receipt still invalidate it.
"""
from project_config import ROOT
from kicad_agents.work_queue import load_json
from boards.matching.component_records.working import FORMAT

# The particular pre-migration processing release and its YAML exporter replacement.
INPUTS = {
    'kicad_agents/workbook_stages.py': (
        'a0132f274c79ce3347b0e0c439f7ff07c79dd71bdb1447852d599f769a5ec4e3',
        '72cb0d1d3eac2b7298ace0a70d106427240f1f189c2fdfd757f2cecfcdc3ebe4'),
    'kicad_agents/kicad_processing_agent.py': (
        'ea1afcb3a14bb63b870a49c19f15e68ea33ee3cf2ccee2675b67fd3668138775',
        'bcccafa8c81e420635429885a5fd24349b17310d8dccf7001d837f3442aa6d87'),
    'boards/matching/component_records/working.py': (
        None, 'ab6ea887d17ec2a8102f1487d36481abda51a653965fc0673ffbd645e8f725b6'),
}


def export_only(stage, before, now):
    if not before or stage not in ('extract', 'match'):
        return False
    expected = dict(before)
    for filename, (old, new) in INPUTS.items():
        if stage == 'extract' and old is None:
            continue
        key = str(ROOT / filename)
        if expected.get(key) != old:
            return False
        expected[key] = new
    return expected == now


def migrated(board, work, files, *, origin=None):
    receipt = load_json(ROOT/'data_not_in_git/component_rollout/receipts'/(board.name+'.json'), {})
    if (receipt.get('status') != 'ok' or receipt.get('id') != board.name
            or receipt.get('run') != (origin or work.parent.name)
            or receipt.get('matches') != files.get(board/'oomp_normalized/oomp/matches.json')):
        return False
    g = work / 'data/generated_data'
    manifest = g / 'generated_manifest.json'
    if receipt.get('manifest') != files.get(manifest):
        return False
    info = load_json(manifest,{})
    return (info.get('format') == FORMAT and
            info.get('analysis_sha256') == receipt['analysis'] == files.get(g/'project.json') and
            len(info['component_files']) == receipt['count'] and
            all(files.get(g/'components'/name) == sha for name,sha in info['component_files'].items()))
