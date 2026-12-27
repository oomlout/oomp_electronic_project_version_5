"""Fast checks plus a disposable end-to-end build from a real cached project."""
import json

import pytest

pytest.importorskip("datasets",reason="Use the isolated generator environment")
import datasets
from jsonschema.exceptions import ValidationError
from PIL import Image
from boards.dataset.working import partition,ROOT,read
from dataset_generator import working
from dataset_generator.loader import records
from dataset_generator.pcb import short_path,bend_rule
from dataset_generator.protocol import SUBSETS,validate,row
from dataset_generator.verify import verify,geometry
from dataset_generator.views import copper,wire_image


def test_transitive_grouping():
    rows=[dict(board_id=str(i),repository=repo,pcb_sha256=pcb,schematic_sha256=sch)
          for i,(repo,pcb,sch) in enumerate([("A","p1","s1"),("B","p1","s2"),
             ("C","p2","s2"),("C","p3","s3"),("D","p3","s3"),("E","p4","s4")])]
    out,excluded=partition(rows,[])
    assert len(excluded)==1
    assert len({r["family"] for r in out if r["board_id"]!="5"})==1
    assert len({r["family"] for r in out})==2


def test_guardrails():
    meta=dict(board_id="x",family="g",split="train")
    def example(name,args):
        return row(meta,"pcb_reconstruction","test",2,"Preview.",(name,args))
    with pytest.raises(ValidationError):
        validate(example("kicad_create_track_segments",{"dry_run":True}))
    with pytest.raises(ValueError,match="preview"):
        validate(example("kicad_sch_update_items",dict(updates=[],dry_run=False)))
    with pytest.raises(ValueError,match="Unknown subset or tool"):
        validate(example("get_schematic_net",{}))
    with pytest.raises(ValueError,match="Image count"):
        validate(dict(example("kicad_get_pads",{}),images=[{}]))


def test_masks_and_bends():
    a,b,c=[0,0],[4,0],[6,2]
    def segment(x,y):
        return dict(kind="segment",start=x,end=y,width=.25,layers=["F.Cu"])
    def pad(x):
        return dict(kind="pad",position=x,size=[1,1],reference="C1",number="1")
    group=[pad(a),segment(a,b),segment(b,c),pad(c)]
    assert short_path(group)==[a,b,c]
    assert "horizontal" in bend_rule([a,b,c])
    assert not bend_rule([a,[8,0],c])
    assert not short_path(group+[segment(a,c)])
    visible=copper({"A":group},"A",focus=[a,c])
    masked=copper({"A":group},"A",group[1:3],[a,c])
    assert visible!=masked
    assert masked==copper({"A":[pad(a),pad(c)]},"A",[],[a,c])
    assert wire_image([(a,b),(b,c)],[(a,b)],[a,b])==wire_image([(b,c)],[],[a,b])


def test_offline_package(tmp_path,monkeypatch):
    board="oomp_project_github_adafruit_2_8_tft_breakout_pcb_adafruit_2_8_tft_breakout_current"
    cache=ROOT/"parts"/board/"oomp_normalized/mcp_assets"
    if not (cache/"schematic/manifest.json").exists():
        pytest.skip("TFT source cache unavailable")
    r=dict(board_id=board,repository="https://github.com/adafruit/2.8-TFT-Breakout-PCB",
           family="tft",split="train",pcb_sha256=read(cache/"routing_manifest.json")["pcb_sha256"],
           schematic_sha256=read(cache/"schematic/manifest.json")["source_sha256"])
    monkeypatch.setattr(working,"inventory",lambda:([r],[]))
    output=working.build(tmp_path,limit=1,cap=8,jobs=1)
    stats=verify(output)
    assert set(stats["subsets"])==set(SUBSETS)
    assert stats["images"]>0
    assert set(datasets.get_dataset_config_names(str(output)))=={"all",*SUBSETS}
    for subset in ("all",*SUBSETS):
        data=datasets.load_dataset(str(output),name=subset,split="train",cache_dir=str(tmp_path/"cache"))
        assert len(data)==(stats["examples"] if subset=="all" else stats["subsets"][subset]["train"])
        if subset=="all":
            repair=next(x for x in data if x["task"]=="route_gap")
            fn=repair["messages"][-1]["tool_calls"][0]["function"]
            assert json.loads(fn["arguments"])["dry_run"]
            args=json.loads(fn["arguments"])
            args["points"][0]["x_mm"]+=1
            fn["arguments"]=json.dumps(args)
            with pytest.raises(ValueError,match="Path mismatch"):
                geometry(repair)
    loaded=list(records(output))
    assert len(loaded)==stats["examples"]
    assert all(set(x)=={"messages","tools","images"} for x in loaded)
    assert all(isinstance(x,Image.Image) for r in loaded for x in r["images"])
    (output/"README.md").write_text("corrupted",encoding="utf8")
    with pytest.raises(ValueError,match="Checksum"):
        verify(output)
