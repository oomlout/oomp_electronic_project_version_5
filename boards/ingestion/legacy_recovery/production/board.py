"""Format recovery for two verified source revisions. All snapshots must agree exactly."""
from pathlib import Path
import json,sys,hashlib,re
from tempfile import TemporaryDirectory
from kicad_agents import kicad_sexpr as sx
from boards.ingestion.legacy_board.working import snapshot
from boards.definitions.sources.working import checksum

COORDINATE='8d5fb9ea5c36ac8322cc7d6ed29aaa45447c181be3d6c42651ecfdb27f5e5538'
REFERENCE='f7304e3fe6ad7107fa24526f3f4361b24f8634df3633db82cc9c76408faf00e3'


def restore(raw,saved):
    """Reuse the literal local mounting coordinate before comparing all KiCad objects."""
    def find(data,tag,position):
        tree=sx.parse(data.decode('utf8'))
        matches=[]
        for f in sx.children(tree,tag):
            if f[1]!='Connector_Molex:Molex_Mini-Fit_Jr_5569-08A2_2x04_P4.20mm_Horizontal':continue
            if sx.child(f,'at')[1:]!=['97.65','71','105']:continue
            for pad in sx.children(f,'pad'):
                at=sx.child(pad,'at')
                if pad[1:4]==['','np_thru_hole','circle'] and at[1:]==[position,'7.3','105'] and not sx.children(pad,'net'):
                    matches.append(at)
        if len(matches)!=1:raise ValueError('Ambiguous source mounting hole')
        return matches[0]
    source=find(raw,'module','12.6')
    find(saved,'footprint','12.599999')
    changed,n=re.subn(rb'\(at\s+12\.599999\s+7\.3\s+105\)',b'(at '+source[1].encode()+b' 7.3 105)',saved)
    if n!=1:raise ValueError('Ambiguous coordinate')
    return changed


def upgrade(path):
    import pcbnew,wx
    log=wx.LogStderr()
    wx.Log.SetActiveTarget(log)
    digest=checksum(path)
    if digest not in (COORDINATE,REFERENCE) or path.parent.name!='original_converted' or path.parent.parent.name!='publish':
        raise ValueError('Unreviewed board conversion')
    with TemporaryDirectory() as tmp:
        out=Path(tmp)/'new.kicad_pcb'
        # Isolate pcbnew from the upstream legacy .pro settings and long paths.
        original=Path(tmp)/'old.kicad_pcb'
        original.write_bytes(path.read_bytes())
        before=pcbnew.LoadBoard(str(original))
        expected=snapshot(before)
        if not expected['components'] or not expected['edges']:raise ValueError('Incomplete PCB geometry')
        pcbnew.SaveBoard(str(out),before)
        if digest==COORDINATE:
            out.write_bytes(restore(path.read_bytes(),out.read_bytes()))
        actual=snapshot(pcbnew.LoadBoard(str(out)))
        if expected!=actual:raise ValueError('PCB geometry differs on reload')
        path.write_bytes(out.read_bytes())
        result=dict(input_sha256=digest,pcb_sha256=checksum(path),version=pcbnew.Version(),
            counts={k:len(v) for k,v in actual.items()},digest=hashlib.sha256(json.dumps(actual,sort_keys=True).encode()).hexdigest(),
            review='Preserved local mounting coordinate on J1' if digest==COORDINATE else 'Native reference property upgrade')
        path.with_name('legacy_upgrade.json').write_text(json.dumps(result,indent=2)+'\n','utf8')
        return result


if __name__=='__main__':print(upgrade(Path(sys.argv[1])))
