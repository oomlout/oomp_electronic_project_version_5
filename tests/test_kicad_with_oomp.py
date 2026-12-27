"""Unit checks and optional offline replay of a captured sample. No live write tools."""
from copy import deepcopy
import json
from pathlib import Path
import os

import pytest
import pyarrow.parquet as pq
import requests
from datasets import load_dataset_builder

from boards.kicad_with_oomp.working import parser,run
from dataset_generator.kicad_with_oomp.dialogue import check,legacy,EXTRA
from dataset_generator.kicad_with_oomp.evidence import Evidence,PART,BOARD
from dataset_generator.kicad_with_oomp.layout import gap,placement,routing,score
from dataset_generator.kicad_with_oomp.release import validate_pair
from dataset_generator.package import sha,SPLITS

META=dict(board_id="demo",family="demo",split="train")


def test_namespaces():
    row=dict(tool_names=["kicad_get_pads"],messages=[dict(tool_calls=[dict(function=dict(name="kicad_get_pads",arguments="{}"))])])
    r=legacy(row)
    assert r["tool_names"]==["kipilot__kicad_get_pads"]
    assert r["messages"][0]["tool_calls"][0]["function"]==dict(name=r["tool_names"][0],arguments="{}")


def test_geometry():
    assert gap([4,1],[0,0],[2,0])==pytest.approx(5**.5)
    assert gap([1,1],[0,0],[2,0])==1
    rule=dict(kind="route",block=1,clearance=.2,width=.2,obstacle=[1,0])
    assert score([[0,1],[2,1]],rule)[0]
    assert not score([[0,2],[2,2]],rule)[0]
    rule=dict(kind="move",radius=1,obstacle=[3,3],bounds=[0,0,10,10],block=1,offset=[0,0],target=[2,2])
    assert score([3,3],rule)[0] and score([.9,9],rule)[0]
    assert score([6,6],rule)==(False,round(32**.5,6))


def test_candidates():
    placements=dict(ref="C1",number="1",offset=[.6,0],radius=1.2)
    track=dict(net="SDA",width=.25,layer="F.Cu")
    for j in range(36):
        for fn,source in [(placement,placements),(routing,track)]:
            pair=fn(META,source,j)
            if not pair:
                continue
            row,choices=pair
            assert choices["chosen"]!=choices["rejected"]
            assert all(json.loads(choices[k][0]["tool_calls"][0]["function"]["arguments"])["dry_run"]
                       for k in ("chosen","rejected"))
            record=json.loads(row["validation_json"])
            assert record["scores"][record["selected"]][0] is False


def test_offline_refusal(tmp_path,monkeypatch):
    def forbidden(*a,**kw):
        pytest.fail("Unexpected network")
    monkeypatch.setattr(requests.Session,"post",forbidden)
    with Evidence(tmp_path/"cache.db") as e:
        with pytest.raises(ValueError,match="Not an evidence tool"):
            e.get(BOARD,"refresh_catalog")
    with Evidence(tmp_path/"cache.db",offline=True) as e:
        with pytest.raises(RuntimeError,match="Offline cache misses"):
            e.get(PART,"catalog_summary")


@pytest.mark.skipif(not os.getenv("KICAD_OOMP_SAMPLE"),reason="Supply a real --sample output for full replay")
def test_snapshot_replay(tmp_path,monkeypatch):
    sample=Path(os.environ["KICAD_OOMP_SAMPLE"])
    def forbidden(*a,**kw):
        pytest.fail("Unexpected network")
    monkeypatch.setattr(requests.Session,"post",forbidden)
    options=parser().parse_args(["--sample","--offline",str(sample/"private/evidence.sqlite"),"--output",str(tmp_path)])
    options.small=True
    options.layouts=10
    root=run(options)
    assert (root/"COMPLETE.json").is_file()
    with Evidence(sample/"private/evidence.sqlite",offline=True) as e:
        bank=e.tools(options.base)
        assert "oomp__get_pinout" in bank and "oomp_project__get_pinout" in bank
        tasks=set()
        for folder in ("sft","preferences"):
            package=root/folder
            assert sha(package/"SHA256SUMS")==sha(sample/folder/"SHA256SUMS")
            for line in (package/"SHA256SUMS").read_text().splitlines():
                h,n=line.split("  ",1)
                assert sha(package/n)==h
            config=load_dataset_builder(str(package),"all").config
            assert set(config.data_files)==set(SPLITS)
            for split,paths in config.data_files.items():
                for path in paths:
                    for row in pq.read_table(path).to_pylist():
                        assert row["split"]==split
                        if folder=="preferences":
                            validate_pair(row,e.validators)
                            flipped=deepcopy(row)
                            flipped["chosen"],flipped["rejected"]=flipped["rejected"],flipped["chosen"]
                            with pytest.raises(ValueError):
                                validate_pair(flipped,e.validators)
                        elif row["subset"] in EXTRA:
                            check(row,e.validators)
                            tasks.add(row["task"])
                        else:
                            assert all(n.startswith("kipilot__") for n in row["tool_names"])
        assert {"reference_to_sheet","pin_labels_differ","independent_reference","route_clearance","place_distance"}<=tasks
