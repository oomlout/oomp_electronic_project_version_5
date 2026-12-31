"""Check native outline geometry when all Edge.Cuts live inside legacy footprints."""
import hashlib
import json
import re
from pathlib import Path
import subprocess
import sys
import tempfile

from boards.ingestion.legacy_board.working import snapshot


def applies(raw):
    return (re.search(rb'\(fp_(?:line|arc|circle)\s[^\r\n]*\(layer "?Edge\.Cuts"?\)', raw)
            and not re.search(rb'\(gr_\w+\s[^\r\n]*\(layer "?Edge\.Cuts"?\)', raw))


def measure(board):
    import pcbnew
    data = snapshot(board)
    if data['edges'] or not data['components']:
        raise ValueError('Expected components and footprint-only outline')
    def point(p):
        return [p.x, p.y]
    edges = []
    for component in board.GetFootprints():
        for item in component.GraphicalItems():
            if item.GetLayerName() != 'Edge.Cuts':
                continue
            kind = item.GetShapeStr()
            if kind not in ('Arc','Line','Circle'):
                raise ValueError('Unsupported footprint outline primitive '+kind)
            edge = [component.GetReference(), kind, item.GetWidth(),
                    point(item.GetStart()), point(item.GetEnd())]
            if kind == 'Arc':
                edge.append(point(item.GetArcMid()))
            if kind == 'Circle':
                edge.append(point(item.GetCenter()))
                edge.append(item.GetRadius())
            edges.append(edge)
    outline = pcbnew.SHAPE_POLY_SET()
    if not edges or not board.GetBoardPolygonOutlines(outline, False) or not outline.OutlineCount():
        raise ValueError('No closed footprint outline without inference')
    data['edges'] = sorted(edges)
    data['outlines'] = [outline.OutlineCount(), outline.TotalVertices()]
    return data


def verify(source, result):
    import pcbnew, wx
    logger = wx.LogStderr()
    wx.Log.SetActiveTarget(logger)
    board = pcbnew.LoadBoard(str(source))
    before = measure(board)
    pcbnew.SaveBoard(str(result), board)
    after = measure(pcbnew.LoadBoard(str(result)))
    for field in before:
        if before[field] != after[field]:
            raise ValueError('KiCad upgrade changed '+field)
    return dict(version=pcbnew.Version(), restored_outer_mount_masks=0,
                counts={k:len(v) for k,v in after.items() if k!='outlines'},
                closed_footprint_outlines=after['outlines'][0],
                digest=hashlib.sha256(json.dumps(after,sort_keys=True).encode()).hexdigest())


def upgrade(path):
    if path.parent.name != 'original_converted' or path.parent.parent.name != 'publish':
        raise ValueError('Expected unpublished board')
    raw = path.read_bytes()
    if b'(module ' not in raw or not applies(raw):
        raise ValueError('Expected an embedded legacy perimeter')
    with tempfile.TemporaryDirectory(prefix='oomp-outline-') as tmp:
        source = Path(tmp)/'old.kicad_pcb'
        result = Path(tmp)/'new.kicad_pcb'
        source.write_bytes(raw)
        exe = Path(sys.base_prefix)/'python.exe'
        p = subprocess.run([str(exe) if exe.is_file() else sys.executable, '-B', '-m',
                            __name__, str(source), str(result)], cwd=Path(__file__).resolve().parents[4],
                           capture_output=True, text=True, timeout=60,
                           creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
        if p.returncode:
            raise ValueError('Footprint outline conversion '+p.stderr[-380:])
        record = json.loads(p.stdout)
        new = result.read_bytes()
        if b'(footprint ' not in new or b'(module ' in new:
            raise ValueError('Unexpected upgrade format')
        record.update(input_sha256=hashlib.sha256(raw).hexdigest(),
                      pcb_sha256=hashlib.sha256(new).hexdigest(),
                      warnings=[x for x in p.stderr.splitlines() if not x.startswith('Adding duplicate image handler')])
        path.write_bytes(new)
        path.with_name('legacy_upgrade.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf8')
        print('    Verified embedded footprint perimeter',record,flush=True)


if __name__ == '__main__':
    print(json.dumps(verify(Path(sys.argv[1]),Path(sys.argv[2]))))
