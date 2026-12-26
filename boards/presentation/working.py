"""Build the presentation package independently of KiCad, Blender and network access."""
import csv
from hashlib import sha256
from functools import lru_cache
from pathlib import Path
from tempfile import TemporaryDirectory

from boards.definitions.working import definition_path,read
from boards.cad.record.working import refresh
from .publication.working import publish, digest, write_notes
from .dimensions.working import draw as dimensions
from .pinout.working import draw as pinout
from .reference.working import draw as reference, previews, views
from kicad_agents.work_queue import load_json


@lru_cache(maxsize=1)
def code_digest():
    return "".join(digest(path) for path in sorted(Path(__file__).parent.rglob("working.py")))


def table(path, rows, fields):
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer=csv.DictWriter(stream,fields,extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def build_files(info,source,out):
    cad=info["cad"]
    if info.get("project_eagle_via_array") and cad["status"]=="ready":
        from .prototyping.working import geometry
        points=geometry(source.parent,cad,info["project_eagle_via_array"])
        cad=dict(cad,prototyping=points)
        info=dict(info,cad=cad)
    images=out/"images"
    images.mkdir(parents=True)
    table(out/"bom.csv", (dict(c,link="https://oom.lt/"+c["oomp_id"] if c["oomp_id"] else "")
                         for c in cad["components"]),
          ["reference","value","footprint","side","status","oomp_id","candidate","link"])
    if cad["status"]=="ready":
        table(out/"pinout.csv",cad["pins"],["reference","pin","name","description","net","side","x","y"])
        dimensions(info,images)
        pinout(info,images)
    reference(info,source,out)
    previews(source,out)


def fingerprint(definition, words, folder, recipe=None):
    state=sha256(((recipe or code_digest())+words+digest(definition)).encode())
    for name,path in views(folder):
        state.update((name+digest(path)).encode())
    return state.hexdigest()


def generate(board,record=None,force=False):
    definition=definition_path(board.parents[1],board.name)
    if not definition.is_file():
        return "unconfigured"
    record=record if record is not None else refresh(board,force)
    title=record.get("title") or record.get("project_board_name") or record["project_file_basename"]
    meta=board/"working.yaml"
    words=read(meta).get("bip_39_3_word_space","") if meta.is_file() else ""
    info=dict(record,id=board.name,title=title,words=words)
    if record["cad"]["status"]=="missing_cad":
        write_notes(board,info,{})
        return "missing_cad"
    norm=board/"oomp_normalized"
    folder=norm/"presentation"
    previous=load_json(norm/"generated_reference.json",{})
    signature=fingerprint(definition, words, folder)
    files=previous.get("files",{})
    if not force and signature==previous.get("signature") and files and all(
            (folder/key).is_file() and digest(folder/key)==value for key,value in files.items()):
        if (board/"README_AI.md").exists() and (board/"README.md").exists():
            return "current"
    scratch=board/"data_not_in_git"
    scratch.mkdir(exist_ok=True,parents=True)
    with TemporaryDirectory(dir=scratch) as temp:
        build_files(info,folder,Path(temp))
        publish(board,Path(temp),info,signature)
    return record["cad"]["status"]
