import hashlib
import json
from pathlib import Path
import shutil

import pyarrow.parquet as pq
import pytest
from datasets import load_dataset

from boards.curriculum.working import DESIGN, prepare
from boards.practice.benchmark import cases,score
from boards.training.data import SPLITS, FOCUS, read, save, selected, workload, rows, digest
from dataset_generator.fundamentals.working import HERE, build, checksums, validate
from dataset_generator.loader import records


@pytest.fixture(scope="module")
def basics(tmp_path_factory):
    return build(tmp_path_factory.mktemp("course")/"practice",10)


def test_offline(basics):
    prompts=set()
    groups={}
    for split in SPLITS:
        for row in rows(basics,split):
            validate(row)
            assert groups.setdefault(row["family"],split)==split
            prompt=row["messages"][1]["content"]
            # Recorded sheets share a reading prompt and differ by image.
            key=(prompt,tuple(i["bytes"] for i in row["images"]))
            assert key not in prompts
            prompts.add(key)
    assert len(prompts)==216
    assert any(r["images"] for r in records(basics))
    for name,count in [("all",216),("fundamentals",None),("starter_workflows",None)]:
        ds=load_dataset(str(basics),name,download_mode="force_redownload")
        assert set(ds)==set(SPLITS)
        if count:
            assert sum(map(len,ds.values()))==count
        else:
            assert set(ds["validation"]["subset"])=={name}


def test_next_call(basics):
    pairs=list(cases(basics,"validation"))
    gold=[g for case,g in pairs]
    assert all(case["messages"][-1]["role"] in ("user","tool") for case,g in pairs)
    assert score(gold,gold)["exact"]==len(gold)>20
    assert score(gold,[])["missing"]==len(gold)
    preview=next(g for g in gold if g["arguments"].get("dry_run"))
    assert score([preview],[dict(preview,arguments={"dry_run":False})])["lost_preview"]==1
    row=next(r for r in rows(basics,"test") if r["task"]=="basic_edit_values")
    row["messages"][4]["tool_calls"][0]["function"]["arguments"]='{"updates":[{"item_id":"invented"}]}'
    with pytest.raises(ValueError,match="Unobserved"):
        validate(row)


def test_training(basics,tmp_path,monkeypatch):
    monkeypatch.syspath_prepend(str(HERE.parents[1]/"boards/training"))
    import register
    import working
    # A small design fixture also works without the full local archive.
    source=tmp_path/"design"
    (source/"provenance").mkdir(parents=True)
    shutil.copytree(HERE.parent/"kipilot",source/"kipilot")
    groups={}
    size=0
    for s in SPLITS:
        p=source/f"data/pcb_reconstruction/{s}-00000.parquet"
        p.parent.mkdir(parents=True,exist_ok=True)
        original=DESIGN/p.relative_to(source)
        if original.exists():
            table=pq.read_table(original).slice(0,128)
        else:
            import pyarrow as pa
            from dataset_generator.package import SCHEMA
            data=list(rows(basics,s))
            table=pa.Table.from_pylist([dict(r,task="route_gap" if i%2 else "read_board",
                board_id="design-"+s,family="design-"+s,id="original-"+str(i)) for i,r in enumerate(data)],schema=SCHEMA)
        pq.write_table(table,p)
        size+=len(table)
        for b in table["board_id"].to_pylist():
            groups[b]=dict(board_id=b,split=s,repository="fixture")
    save(source/"provenance/build.json",dict(examples=size))
    (source/"provenance/boards.jsonl").write_text("".join(json.dumps(v)+"\n" for v in groups.values()))
    checksums(source)
    bundle=tmp_path/"bundle"
    prepare(source,basics,bundle)
    counts=read(bundle/"setup/counts.json")
    template=json.dumps(dict(config={},description=dict(stages=[{}],end_condition={},
        metric_explanations={"validation.loss":{},"test.loss":{}},live_explanations={"steps":{},"plateau":{}},
        validation_failures={"rules":[]})))
    plan=dict(dataset_id="fixture",digest="a"*64,implementation={},curriculum=True,runs={})
    for phase in register.CURRICULUM:
        parent=working.parent_phase(phase,plan)
        assert parent=={"coarse":"foundation","refiner":"coarse"}.get(phase)
        plan["runs"][phase]={}
        cfg=register.package(template,plan,counts,phase,parent)["config"]
        if phase=="smoke":
            continue
        actual=list(selected(bundle/"training-input","train",cfg))
        assert len(actual)==cfg["train_rows"]
        assert sum(r["task"].startswith("basic_") for r in actual)==cfg["practice_rows"]
        if phase=="refiner":
            assert all(r["task"] in FOCUS or r["task"].startswith("basic_") for r in actual)
        assert len(list(selected(bundle/"training-input","validation",cfg)))==cfg["panels"]["validation"]
    assert working.parent_phase("coarse",dict(runs={"smoke":{}})) is None
    assert workload({"basic_new":100,"route_gap":36,"ordinary":4},"refiner")== (36,4)
    # Exercise registration and launch-file installation against a local stub only.
    seeds=tmp_path/"data/seeds"
    seeds.mkdir(parents=True)
    seed=seeds/"qwen3.5-9b.json"
    save(seed,{})
    (tmp_path/"qwen_seed.py").write_bytes(b"")
    monkeypatch.setattr(register,"MONITOR",tmp_path)
    catalog=read(bundle/"setup/catalog.json")
    posted={}
    def fake_api(path,payload=None):
        if path=="/api/agent-guide":
            return dict(creation=dict(enabled=True,starts_training=False,datasets=[],
                        seeds=[dict(model_id=register.MODEL,manifest_sha256=digest(seed))]),
                        documents=[dict(path="templates/qwen35-run.json",content=template),
                                   dict(path="templates/group.json",content="{}")])
        if path.startswith("/api/dataset?id="):
            return catalog["description"]
        if path=="/api/agent/runs":
            phase=payload["config"]["phase"]
            posted[phase]=payload
            return dict(id=phase,serial=len(posted),detail="/detail/"+phase)
        if path.startswith("/detail/"):
            req=posted[path.split("/")[-1]]
            return dict(run=dict(agent_request_sha256=hashlib.sha256(register.canonical(req)).hexdigest()))
        if path=="/api/agent/groups":
            assert payload["run_ids"]==list(register.CURRICULUM)
            assert [l["to"] for l in payload["links"]]==list(register.CURRICULUM[1:])
        return dict(database="mock")
    monkeypatch.setattr(register,"api",fake_api)
    register.register(bundle,bundle/"setup",True,True)
    assert posted["coarse"]["config"]["parent_run"]=="foundation"
    assert posted["refiner"]["config"]["parent_run"]=="coarse"
    assert len(list(bundle.glob("train_*.bat")))==3
    assert read(bundle/"kicad_trainer/plan.json")["curriculum"]
