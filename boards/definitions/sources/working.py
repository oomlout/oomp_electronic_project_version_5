"""Materialize original inputs and preserve downloaded evidence beside a definition."""
from hashlib import sha256
from pathlib import Path
import shutil
import os
import tempfile

from boards.definitions.working import definition_path, read, save


def checksum(path):
    return sha256(path.read_bytes()).hexdigest()


def checked(base, name):
    part = Path(name)
    if part.anchor or ".." in part.parts or not part.parts or not (base/part).resolve().is_relative_to(base.resolve()):
        raise ValueError(f"Invalid source path {name}")
    return base/part


def copy_file(src, dest):
    dest.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=dest.parent,delete=False) as stream:
        tmp=Path(stream.name)
    try:
        shutil.copy2(src,tmp)
        if checksum(src)!=checksum(tmp):
            raise ValueError(f"Source changed during copy: {src}")
        os.replace(tmp,dest)
    finally:
        tmp.unlink(missing_ok=True)


def materialize(board):
    path=definition_path(board.parents[1],board.name)
    original=board/"oomp_normalized/original"
    if not path.is_file():
        return original
    record=read(path)
    source=path.parent/"original"
    if not source.is_dir():
        return original
    if source.resolve()!=source or original.resolve()!=original:
        raise ValueError(f"Linked original directory for {board.name}")
    manifest=source/"source_manifest.yaml"
    saved=read(manifest) if manifest.is_file() else {}
    expected=original/"source_manifest.yaml"
    prior=read(expected) if expected.is_file() else {}
    previous={item["path"]:item["sha256"] for item in prior.get("files",[])}
    files={entry["path"]:entry for entry in saved.get("files",[])}
    names=record.get("source",{}).get("files") or list(files)
    if not names:
        names=[item.relative_to(source).as_posix() for item in sorted(source.rglob("*"))
               if item.is_file() and item.name!="source_manifest.yaml"]
    pending=[]
    entries=[]
    for name in names:
        src=checked(source,name)
        dest=checked(original,name)
        digest=checksum(src)
        if not dest.is_file() or checksum(dest)!=digest:
            if dest.exists() and checksum(dest)!=previous.get(name):
                raise RuntimeError(f"Local original was edited. Review it against {src} before rebuilding.")
            pending.append((src,dest))
        entries.append(dict(files.get(name,{}),path=name,sha256=digest))
    fmt="kicad" if "working.kicad_pcb" in names else "eagle" if "working.brd" in names else "missing"
    data=dict(saved, format=fmt,files=entries,upstream_design=record["project_file_path"],
              upstream_repository=record["project_git_url"],upstream_ref=record["project_git_ref"])
    for src,dest in pending:
        copy_file(src,dest)
    if data!=prior:
        save(expected,data)
    return original


def capture(board):
    """Save sources after an explicit upstream refresh. Never replace edited inputs."""
    from action_migrate_board_sources import inputs
    path=definition_path(board.parents[1],board.name)
    if not path.is_file():
        return
    fmt, sources=inputs(board)
    if not sources:
        return
    root=path.parent/"original"
    manifest=root/"source_manifest.yaml"
    prior=read(manifest) if manifest.exists() else {}
    previous={entry["path"]:entry["sha256"] for entry in prior.get("files",[])}
    entries=[]
    pending=[]
    for src,relative in sources:
        name=relative.as_posix()
        target=checked(root,name)
        digest=checksum(src)
        if target.exists() and checksum(target) not in (previous.get(name),digest):
            raise RuntimeError(f"Downloaded files would replace edited source: {target}")
        entries.append(dict(path=name,sha256=digest,archive_path=src.relative_to(board).as_posix()))
        pending.append((src,target))
    for src,target in pending:
        copy_file(src,target)
    data=read(path)
    save(manifest,dict(format=fmt,files=entries,warnings=[],upstream_design=data["project_file_path"],
                       upstream_repository=data["project_git_url"],upstream_ref=data["project_git_ref"]))
    from boards.definitions.working import update_inputs
    update_inputs(path,dict(source=dict(format=fmt,folder="original",files=[row["path"] for row in entries],warnings=[])))
    materialize(board)
