"""Check KiCad's native translation of a v5 PCB before accepting the converted copy."""
from pathlib import Path
import hashlib,json,shutil,subprocess,sys,tempfile,os


def snapshot(board):
    def xy(p):
        return [p.x,p.y]
    def layer_set(item):
        return list(item.GetLayerSet().Seq())
    components=[]
    for f in board.GetFootprints():
        pads=sorted([p.GetNumber(),p.GetNetname(),xy(p.GetPosition()),xy(p.GetSize()),xy(p.GetDrillSize()),
                     p.GetOrientationDegrees(),int(p.GetShape()),layer_set(p)] for p in f.Pads())
        components.append([f.GetReference(),f.GetValue(),f.GetFPIDAsString(),xy(f.GetPosition()),
                           f.GetOrientationDegrees(),f.IsFlipped(),pads])
    routes=sorted([x.GetClass(),x.GetNetname(),xy(x.GetStart()),xy(x.GetEnd()),[x.GetWidth(layer) for layer in layer_set(x)] if hasattr(x,'GetDrillValue') else x.GetWidth(),layer_set(x),
                   x.GetDrillValue() if hasattr(x,'GetDrillValue') else 0] for x in board.GetTracks())
    zones=sorted([z.GetNetname(),layer_set(z),z.Outline().TotalVertices()] for z in board.Zones())
    def edge(s):
        if s.GetClass()=='PCB_TARGET':
            return [s.GetClass(),xy(s.GetPosition()),int(s.GetShape()),s.GetSize(),s.GetWidth()]
        if not hasattr(s,'GetShapeStr'):raise ValueError('Review edge item '+s.GetClass())
        return [s.GetShapeStr(),xy(s.GetStart()),xy(s.GetEnd()),s.GetWidth()]
    edges=sorted(edge(s) for s in board.GetDrawings() if s.GetLayerName()=='Edge.Cuts')
    return dict(components=sorted(components),routes=routes,zones=zones,edges=edges)


def restore_mount_layers(output,before,after):
    """Check whether saving changed only the spelling of unconnected mount layer masks."""
    if any(before[k]!=after[k] for k in ('routes','zones','edges')):return 0
    if len(before['components'])!=len(after['components']):return 0
    candidates=0
    for a,b in zip(before['components'],after['components']):
        if a==b:continue
        if a[:6]!=b[:6] or 'MountingHole' not in a[2] or len(a[6])!=1 or len(b[6])!=1:return 0
        pad=a[6][0]
        updated=b[6][0]
        if pad[:-1]!=updated[:-1] or pad[1] or pad[3]!=pad[4]:return 0
        # KiCad 10 numbers its outer copper layers 0 and 2. Require the
        # exact original layer set after restoring explicit F.Cu and B.Cu.
        if pad[-1] not in ([0,2],[0,2,5]) or not set(pad[-1])<set(updated[-1]):return 0
        candidates+=1
    if not candidates:return 0
    if __name__=='__main__':sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
    from kicad_agents import kicad_sexpr as sx
    tree=sx.parse(output.read_text('utf8'))
    changed=0
    for footprint in sx.children(tree,'footprint'):
        if 'MountingHole' not in footprint[1]:continue
        for pad in sx.children(footprint,'pad'):
            if pad[2]!='thru_hole' or sx.children(pad,'net'):continue
            layers=sx.child(pad,'layers')
            if layers and '*.Cu' in layers:
                layers[1:]=[sx.q('F.Cu'),sx.q('B.Cu'),*[x for x in layers[1:] if x!='*.Cu']]
                changed+=1
    if changed!=candidates:return 0
    output.write_text(sx.document(tree),encoding='utf8')
    return changed


def checked_copy(source,output):
    import pcbnew,wx
    logger=wx.LogStderr()
    wx.Log.SetActiveTarget(logger)
    a=pcbnew.LoadBoard(str(source))
    original=snapshot(a)
    if not original['components'] or not original['edges']:raise ValueError('No component or edge geometry')
    pcbnew.SaveBoard(str(output),a)
    b=pcbnew.LoadBoard(str(output))
    after=snapshot(b)
    restored=0
    if original!=after and a.GetCopperLayerCount()==b.GetCopperLayerCount()==2:
        restored=restore_mount_layers(output,original,after)
        if restored:
            after=snapshot(pcbnew.LoadBoard(str(output)))
    for key,rows in original.items():
        if rows!=after[key]:
            raise ValueError('KiCad upgrade changed '+key)
    return dict(version=pcbnew.Version(),restored_outer_mount_masks=restored,counts={k:len(v) for k,v in after.items()},
                digest=hashlib.sha256(json.dumps(after,sort_keys=True).encode()).hexdigest())


def upgrade(path):
    # Operate only on a disposable project copy. Publish bytes after reopening and comparing.
    path=Path(path)
    if path.parent.name!='original_converted' or path.parent.parent.name!='publish':
        raise ValueError('Expected an unpublished original_converted folder')
    raw=path.read_bytes()
    if b'(module ' not in raw:raise ValueError('Not a legacy board')
    with tempfile.TemporaryDirectory(prefix='pcb5-') as name:
        folder=Path(name)
        start=folder/'old.kicad_pcb'
        result=folder/'new.kicad_pcb'
        start.write_bytes(raw)
        r=subprocess.run([str(Path(sys.base_prefix)/'python.exe') if (Path(sys.base_prefix)/'python.exe').is_file() else sys.executable,str(Path(__file__).resolve()),str(start),str(result)],cwd=folder,
                         capture_output=True,text=True,timeout=30,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
        if r.returncode:raise ValueError('Legacy conversion '+r.stderr[-500:])
        report=json.loads(r.stdout)
        report['warnings']=[line for line in r.stderr.splitlines() if not line.startswith('Adding duplicate image handler')]
        report['input_sha256']=hashlib.sha256(raw).hexdigest()
        new=result.read_bytes()
        if b'(footprint ' not in new or b'(module ' in new:raise ValueError('Upgrade format')
        report['pcb_sha256']=hashlib.sha256(new).hexdigest()
        path.write_bytes(new)
        path.with_name('legacy_upgrade.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')
    print('    Legacy PCB verified',report,flush=True)
    return report


if __name__=='__main__':
    print(json.dumps(checked_copy(Path(sys.argv[1]),Path(sys.argv[2]))))
