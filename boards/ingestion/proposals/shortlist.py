"""Rank a local GitHub path inventory without making network requests."""
import csv
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
from urllib.parse import quote

import yaml

from boards.ingestion.proposals.working import ROOT, STAGE

RESEARCH = ROOT / "data_not_in_git/research/project_candidates"
SKIP = re.compile(
    r"freerouting|pcbench|trycua/|kbplacer|polymorphicblocks|kicad.gigalib|"
    r"atopile/packages|demolib|freecad-pcb|eagle-to-kicad|kicad-mcp|"
    r"proguard|kicad[-_](lib|tools|block)|/blank|[-_]blank|/output/|/scripts/|template|kicad.library|footprints|dataset|stm32_?samples|stm8_samples|"
    r"(^|[/ _.-])(panels?|panelized|examples?|backup[s]?|bak|old|archive[d]?|"
    r"obsolete|deprecated|tests?|fixtures?|demos?|samples?|raw|generated|normalized|"
    r"development|autosave|cache|tutorial|practice|tmp|untitled|panelization)([/ _.-]|$)", re.I)
PRO = {".pro": "legacy project lead", ".kicad_pro": "project lead",
       ".brd": "BRD path", ".kicad_pcb": "KiCad PCB path"}


def identity(repo, filename):
    return repo.lower(), str(PurePosixPath(filename).with_suffix("")).lower()


def live_sources():
    live = set()
    for path in (ROOT/"config/part_details").glob("*/working.yaml"):
        with path.open(encoding="utf-8-sig") as stream:
            header = stream.read(8192)
        values = dict(re.findall(r"^(project_github_url|project_file_path):[ \t]*([^\r\n]+)", header, re.M))
        if len(values) != 2:
            raise ValueError("Check live source " + path.parent.name)
        repo = values["project_github_url"].strip(" '\"/").lower().removeprefix("https://github.com/").removesuffix(".git")
        live.add((repo, values["project_file_path"].strip(" '\"").lower()))
    return live


def make_row(repo, filename, revision, blob="", **extra):
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", repo) or not re.fullmatch("[0-9a-f]{40}", revision):
        raise ValueError(repo)
    key = hashlib.sha256((repo.lower()+"/"+filename).encode()).hexdigest()[:12]
    url = f"https://github.com/{repo}/blob/{revision}/"
    return dict(key=key, project=extra.pop("project", PurePosixPath(filename).stem),
                repository=repo, path=filename, revision_sha=revision, blob=blob,
                source=url+quote(filename), schematic=url+quote(extra.pop("sheet")) if extra.get("sheet") else "",
                **extra)


def assemble():
    live = live_sources()
    repos = {k[0] for k in live}
    events = {e["key"]: e for e in map(json.loads, (STAGE/"events.jsonl").read_bytes().splitlines())}
    main, reserve, held, used, blobs = [], [], [], set(live), set()
    packets = [json.loads(f.read_bytes()) for f in sorted((STAGE/"packets").glob("*.json"))]
    original = yaml.safe_load((RESEARCH/"github_candidates.yaml").read_bytes())["candidates"]
    for v in packets + original:
        repo, path = v["repository"], v["pcb_path"]
        k = identity(repo, path)
        if k in used:
            raise ValueError("Duplicate reviewed board " + str(k))
        used.add(k)
        repos.add(repo.lower())
        blob = v.get("pcb_blob") or next((f["git_blob_sha"] for f in v.get("source_files",[]) if f["path"]==path),"")
        if blob:
            blobs.add(blob)
        row = make_row(repo,path,v["revision_sha"],blob,project=v["project"],sheet=v["schematic_path"],
                       notes=v.get("notes",v.get("research_question","")), licence=v.get("licence_source",""))
        if v in original:
            row.update(evidence="prior pair review", action="Pin bytes and check child sheets and licence",
                       group="Earlier shortlist")
        else:
            event = events[row["key"]]
            row.update(packet="packets/"+row["key"]+".json", group="Staged sources")
            if event["status"]=="hold":
                row.update(evidence="hold",action=event["detail"], group="Repair")
                held.append(row)
                continue
            row.update(evidence="staged pair", proposed_id=event["detail"],
                       action="Check hardware licence scope" if v.get("status")=="license_review"
                       else "Review notices and validate CAD in isolation")
        main.append(row)
    for v in json.loads((RESEARCH/"dangerous_review/legacy_checks.json").read_bytes()):
        k = identity(v["repository"],v["pcb_path"])
        if k in used or v["pcb_blob"] in blobs:
            continue
        blobs.add(v["pcb_blob"])
        used.add(k)
        row = make_row(v["repository"],v["pcb_path"],v["revision_sha"],v["pcb_blob"],sheet=v["schematic_path"],
                       evidence=v["pcb_type"],group="Legacy checks",action="Review import format, dependencies and licensing")
        (held if "binary" in (v["pcb_type"],v["schematic_type"]) else reserve).append(row)
    hits = []
    for source in ["publishers","boards"]:
        hits.extend(json.loads((STAGE/"inventory"/(source+".json")).read_bytes()))
    def rank(x):
        repo,path,_,_ = x
        kind = [".kicad_pcb",".brd",".kicad_pro",".pro"].index(PurePosixPath(path).suffix)
        return kind, repo.lower(), path.count("/"), path.lower()
    for repo,path,revision,blob in sorted(hits,key=rank):
        k = identity(repo,path)
        if k in used or SKIP.search(repo+"/"+path):
            continue
        used.add(k)
        ext = PurePosixPath(path).suffix
        pcb = ext in (".brd",".kicad_pcb")
        if pcb and blob in blobs:
            continue
        if pcb:
            blobs.add(blob)
        mirror = repo.lower()=="mcauser/grove-eagle"
        group = "Grove mirror" if mirror else "Board paths" if pcb else "Project discovery"
        task = {"Grove mirror":"Trace to original publisher, group versions and check XML pair",
                "Board paths":"Find the matching schematic and validate file formats",
                "Project discovery":"Find actual PCB and schematic before assigning a board"}[group]
        row = make_row(repo,path,revision,blob,group=group,evidence=PRO[ext],action=task)
        if mirror or repo.lower() in repos:
            reserve.append(row)
        else:
            main.append(row)
        repos.add(repo.lower())
    order = ["reCamera B101 v1.2","Bus Pirate multi-bus adapter 1 REV1","reCamera B201 vertical USB-C",
             "Dual RS-232 adapter 1 REV0","reCamera S101 OV5647 v1.1"]
    # Preserve the earlier curated priority order. Keep related designs together.
    main.sort(key=lambda x: order.index(x["project"]) if x["project"] in order
              else len(order) if x["group"] == "Staged sources" else len(order)+1)
    staged_count = sum(x["group"]=="Staged sources" for x in main)
    main[5:staged_count] = sorted(
        [x for x in main[5:] if x["group"]=="Staged sources"],key=lambda x:x["project"])
    for i,x in enumerate(main,1):
        x["rank"] = i
        x["batch"] = 1 if i<=5 else 2+(i-6)//25
    return main,reserve,held


def write():
    main,reserve,held=assemble()
    rows=main+reserve+held
    assert len({v["key"] for v in rows})==len(rows)
    layouts = [v for v in main+reserve if v["path"].endswith((".brd",".kicad_pcb"))]
    print(len(layouts), "layout paths")
    for name,items in (("queue",main),("alternates",reserve),("holds",held),("layouts",layouts)):
        keys = ["rank","batch","key","group","project","repository","evidence","action","source","schematic",
                "path","revision_sha","blob","notes","licence","packet","proposed_id"]
        with (STAGE/(name+".csv")).open("w",newline="",encoding="utf-8-sig") as out:
            writer=csv.DictWriter(out,fieldnames=keys)
            writer.writeheader()
            for v in items:
                writer.writerow({k:("'"+str(x) if str(x).lstrip().startswith(("=","-","+","@")) else x)
                                 for k,x in v.items()})
    (STAGE/"plan.json").write_text(json.dumps(dict(queue=main,alternates=reserve,holds=held),
                                              indent=2,ensure_ascii=False)+"\n",encoding="utf8")
    for group in (main,reserve,held):
        from collections import Counter
        print(len(group), len({x["repository"].lower() for x in group}), Counter(x["evidence"] for x in group))


if __name__ == "__main__":
    write()

