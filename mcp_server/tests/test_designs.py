import asyncio
import base64
from io import BytesIO
import json
import math
from pathlib import Path
import socket
import subprocess
import sys
import time
from urllib.error import HTTPError
from urllib.request import Request,urlopen

import pytest
from PIL import Image

from mcp_server.classification.working import classify,complexity
from mcp_server.path.working import path
from mcp_server.routing.working import analyse, length, routing
from mcp_server.storage.working import ROOT,board_dir

ADXL = "oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current"
PCB = b"""(kicad_pcb (version 20171130)
(layers (0 Top signal) (31 Bottom signal))
(net 1 "DATA")
(module Demo (layer Top) (at 0 0) (fp_text reference J1)
  (pad 1 smd rect (at 0 0) (size 1 1) (layers Top) (net 1 "DATA")))
(footprint Demo (layer Bottom) (at 6 8) (property "Reference" "U2")
  (pad 4 smd rect (at 0 0) (size 1 1) (layers Bottom) (net 1 "DATA")))
(segment (start 0 0) (end 3 4) (width 0.2) (layer Top) (net 1))
(segment (start 3 4) (end 6 8) (width 0.3) (layer Bottom) (net 1))
(segment (start 3 4) (end 3 10) (width 0.3) (layer Top) (net 1))
(via (at 3 4) (size 0.6) (drill 0.3) (layers Top Bottom) (net 1))
(zone (net 1) (layer Bottom) (polygon (pts (xy 0 0)(xy 5 5))))
)"""


def test_geometry():
    report,features = analyse(PCB)
    assert report["summary"]["copper_layers"]==["F.Cu","B.Cu"]
    assert report["summary"]["length_by_layer_mm"]=={"F.Cu":11,"B.Cu":5}
    assert report["summary"]["trace_length_mm"]==16
    assert report["warnings"] and report["nets"][0]["zones"]==1
    items = features["DATA"]
    selected = path(items,("J1","1"),("U2","4"))
    assert selected["length_mm"]==10
    assert selected["via_count"]==1 and selected["items"][1]["to_layer"]=="B.Cu"
    without = [f for f in items if f["kind"]!="via"]
    assert path(without,("J1","1"),("U2","4"))["status"]=="unresolved"
    with pytest.raises(ValueError):
        path(items,("J1","9"),("U2","4"))


def test_arcs():
    arc = dict(kind="arc",start=(1,0),mid=(0,-1),end=(0,1))
    assert length(arc)==pytest.approx(1.5*math.pi)
    assert length(dict(arc,mid=(0,1),end=(-1,0)))==pytest.approx(math.pi)
    assert length(dict(arc,mid=(0,0),end=(-1,0)))==2


def test_eagle_layer_mismatch():
    raw = PCB.replace(b"(31 Bottom signal)",b"(1 In1.Cu signal) (2 In2.Cu signal) (31 Bottom signal)")
    report,_ = analyse(raw,b'<param name="layerSetup" value="(1*16)"/>')
    assert report["summary"]["layer_count"]==2
    assert report["summary"]["kicad_layer_count"]==4


def test_cache_and_edits(tmp_path):
    base = tmp_path/"board/oomp_normalized"
    pcb = base/"original_converted/working.kicad_pcb"
    pcb.parent.mkdir(parents=True)
    pcb.write_bytes(PCB)
    report,_ = routing(base)
    target = base/"mcp_assets/routing.json"
    stamp = target.stat().st_mtime_ns
    assert routing(base)[0]==report and target.stat().st_mtime_ns==stamp
    pcb.write_bytes(PCB.replace(b"3 10",b"3 11"))
    assert routing(base)[0]["summary"]["trace_length_mm"]==17
    target.write_text("manual")
    with pytest.raises(ValueError):
        routing(base)
    assert target.read_text()=="manual"


def test_legacy_plot_and_cache(tmp_path, monkeypatch):
    from mcp_server.images import working as plots
    pcb = tmp_path/"design.kicad_pcb"
    pcb.write_bytes(PCB)
    temp = tmp_path/"export"
    temp.mkdir()
    (temp/"working-F_SilkS.svg").touch()
    (temp/"working-Bottom.svg").touch()
    monkeypatch.setattr(plots,"find_kicad_cli",lambda:"kicad-cli")
    monkeypatch.setattr(plots.subprocess,"run",lambda *a,**kw:subprocess.CompletedProcess([],0))
    result = plots.plot(pcb,["F.Silkscreen","B.Cu"],temp)
    assert result["F.Silkscreen"].name=="working-F_SilkS.svg"
    assert result["B.Cu"].name=="working-Bottom.svg"
    args = pcb, {"pcb_sha256":"test"}, {"project_board_name":"Example"}
    key = plots.image_key(*args)
    manifest = dict(**key, layers={"B.Cu":{"empty":True}})
    assert plots.active_layers(manifest,key)["B.Cu"]["empty"]
    pcb.with_name("working.kicad_pro").write_text("{}")
    assert not plots.active_layers(manifest,plots.image_key(*args))


def test_types():
    assert "sensor_breakout" in classify(dict(project_board_name="ADXL345"),[])["types"]
    assert "simple_breakout" in classify(dict(project_board_name="DIP breakout"),[])["types"]
    assert classify(dict(mcp=dict(types=["logic_analyzer"])),[])["source"]=="authored"
    assert complexity(1,dict(tracks=2,vias=1,layer_count=2))["level"]=="simple"
    assert complexity(202,dict(tracks=2010,vias=300,layer_count=4))["level"]=="advanced"
    for invalid in ("../config", "C:/", "unknown", ADXL+"/../x"):
        with pytest.raises(ValueError):
            board_dir(invalid)


async def exercise(transport):
    from mcp import Client
    async with Client(transport) as client:
        names = {t.name for t in (await client.list_tools()).tools}
        assert {"get_net_route","measure_route","search_boards","get_board_image"} <= names
        assert {"search_board_patterns","get_board_blocks","compare_functional_blocks"} <= names
        result = await client.call_tool("search_board_patterns",dict(
            group_by="board",functions=["sensor/environmental/bme680","level_translation"],status="complete"))
        assert "d42e21" in {item["board"] for item in result.structured_content["items"]}
        block = await client.call_tool("get_board_blocks",dict(identifier="d42e21",block="B3",net="SCK_3V"))
        assert block.structured_content["items"][0]["terminal"]=="IC1.4"
        pair = await client.call_tool("compare_functional_blocks",dict(
            board_a="0c4fe4",block_a="B3",board_b="fc6419",block_b="B3"))
        assert pair.structured_content["signature_comparison"]["placement"]=="different"
        diagram = await client.call_tool("get_board_image",dict(identifier=ADXL,layer="functional_blocks"))
        assert not diagram.is_error and diagram.content[-1].type=="image"
        assert (await client.list_resources()).resources
        assert (await client.list_resource_templates()).resource_templates
        assert (await client.list_prompts()).prompts
        assert "get_board_image" in (await client.read_resource("oomp-project://docs/agent")).contents[0].text
        r = await client.call_tool("search_boards",dict(query="ADXL345 STEMMA QT",board_type="sensor_breakout",
                                                        generate_layers=["F.Cu"],limit=1))
        assert not r.is_error, r.content
        item = r.structured_content["items"][0]
        assert item["id"]==ADXL
        search = await client.call_tool("search_boards",dict(query="ADXL345 STEMMA QT",schematic_symbol="ADXL343",
            schematic_net="INT1",schematic_pin="SCL",has_schematic=True,limit=1,generate_schematic=True))
        assert search.structured_content["items"][0]["schematic"]["counts"]["sheets"]==1
        sch = await client.call_tool("get_schematic",dict(identifier=ADXL))
        image_uri = sch.structured_content["sheets"][0]["image_uri"]
        assert base64.b64decode((await client.read_resource(image_uri)).contents[0].blob).startswith(b"\x89PNG")
        zoom = await client.call_tool("get_schematic_image",dict(identifier=ADXL,reference="U1"))
        assert not zoom.is_error and zoom.content[-1].type=="image"
        net = await client.call_tool("get_schematic_net",dict(identifier=ADXL,net="INT1"))
        assert {(p["reference"],p["pin"]) for p in net.structured_content["items"]}=={("JP1","6"),("U1","8")}
        assert (await client.call_tool("get_schematic_image",dict(identifier=ADXL,sheet=0))).is_error
        match = await client.call_tool("compare_schematic_pcb",dict(identifier=ADXL,net="INT1"))
        assert match.structured_content["items"][0]["status"]=="same"
        uri = item["images"]["F.Cu"]["uri"]
        raw = base64.b64decode((await client.read_resource(uri)).contents[0].blob)
        assert raw.startswith(b"\x89PNG")
        r = await client.call_tool("get_board_image",dict(identifier=ADXL,layer="F.Cu",net="INT1"))
        assert not r.is_error and r.content[-1].type=="image"
        assert "pixel box" in r.content[0].text
        with Image.open(BytesIO(base64.b64decode(r.content[-1].data))) as image:
            assert image.width>500
        r = await client.call_tool("measure_route",dict(identifier=ADXL,net="INT1",from_ref="U1",from_pad="8",to_ref="JP1",to_pad="6"))
        assert r.structured_content["length_mm"]==pytest.approx(12.424122)
        assert (await client.call_tool("get_board_image",dict(identifier=ADXL,layer="../working.yaml"))).is_error
        assert (await client.call_tool("search_boards",dict(limit=0))).is_error


def test_stdio():
    sdk = pytest.importorskip("mcp")
    asyncio.run(exercise(sdk.StdioServerParameters(command=sys.executable,args=["-m","mcp_server","stdio"],cwd=ROOT)))


def test_loopback():
    pytest.importorskip("mcp")
    with socket.socket() as sock:
        sock.bind(("127.0.0.1",0))
        port = sock.getsockname()[1]
    base = f"http://127.0.0.1:{port}"
    proc = subprocess.Popen([sys.executable,"-m","mcp_server","serve","--port",str(port)],cwd=ROOT)
    try:
        deadline = time.monotonic()+120
        while True:
            try:
                with urlopen(base+"/health",timeout=5) as response:
                    assert json.load(response)["boards"]>0
                break
            except OSError:
                if proc.poll() is not None or time.monotonic()>deadline:
                    raise
                time.sleep(.25)
        asyncio.run(exercise(base+"/mcp"))
        assert b"Board inspector" in urlopen(base).read()
        assert urlopen(base+"/image/"+ADXL+"/F.Cu").read().startswith(b"\x89PNG")
        req = Request(base+"/api/tools/search_boards",b'{"board_type":"logic_analyzer"}',{"Content-Type":"application/json"})
        assert json.load(urlopen(req))["total"]>=1
        with pytest.raises(HTTPError) as exc:
            urlopen(Request(base+"/health",headers={"Origin":"https://example.org"}))
        assert exc.value.code==403
    finally:
        proc.terminate()
        proc.wait(timeout=12)
