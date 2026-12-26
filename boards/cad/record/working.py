"""Update the machine-owned CAD section without reformatting authored YAML."""
import os
from hashlib import sha256
from pathlib import Path
from tempfile import NamedTemporaryFile
import json
import yaml
from boards.cad.working import evidence, extract
from boards.definitions.working import definition_path, identifier

START = b"# BEGIN generated CAD (edit connector_overrides above this line)"
END = b"# END generated CAD"
LOADER = getattr(yaml,"CSafeLoader",yaml.SafeLoader)


def refresh(board, force=False):
    path = definition_path(board.parents[1], board.name)
    raw = path.read_bytes()
    head,marker,tail = raw.partition(START)
    record = yaml.load(head, Loader=LOADER)
    if identifier(record)!=board.name or "cad" in record:
        raise ValueError(f"Check taxonomy or reserved cad field in {path}")
    if marker and not tail.rstrip().endswith(END):
        raise ValueError(f"Preserve authored notes above the generated section in {path}")
    pcb, matches = evidence(board)
    digest = sha256(json.dumps(record.get("connector_overrides",{}),sort_keys=True).encode())
    raster = record.get("project_eagle_dimension_raster")
    if raster:
        digest.update(json.dumps(raster,sort_keys=True).encode())
        for asset in (board/"oomp_normalized/original/working.brd",
                      Path(__file__).parents[1]/"outline/raster/working.py"):
            digest.update(sha256(asset.read_bytes()).digest())
    from kicad_agents import kicad_processing_agent
    for asset in (pcb,matches,Path(__file__),Path(kicad_processing_agent.__file__),Path(__file__).parents[1]/"working.py",
                  Path(__file__).parents[1]/"outline/working.py",Path(__file__).parents[1]/"connectors/working.py",
                  Path(__file__).parents[1]/"connectors/pi/working.py"):
        digest.update(asset.name.encode())
        if asset.is_file():
            digest.update(sha256(asset.read_bytes()).digest())
    signature = digest.hexdigest()
    old = yaml.load(tail,Loader=LOADER)["cad"] if marker else {}
    if not force and old.get("input_sha256")==signature:
        return dict(record,cad=old)
    data = dict(input_sha256=signature, **extract(board, record.get("connector_overrides"),
                                                  dimension_raster=raster))
    body = yaml.dump({"cad":data},Dumper=getattr(yaml,"CSafeDumper",yaml.SafeDumper),
                     sort_keys=False,allow_unicode=True,width=120).encode()
    new = head.rstrip()+b"\n\n"+START+b"\n"+body+END+b"\n"
    if new != raw:
        if path.read_bytes()!=raw:
            raise RuntimeError(f"Definition changed during extraction: {path}")
        with NamedTemporaryFile(dir=path.parent,delete=False) as out:
            out.write(new)
        os.replace(out.name,path)
    return dict(record,cad=data)
