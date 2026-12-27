"""Maintainer utility. Snapshot the installed KiPilot tool contracts over stdio."""
import json
from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data_not_in_git/kipilot-mcp"
HERE = Path(__file__).with_name("kipilot")
NAMES = """kicad_list_open_documents kicad_get_board_summary kicad_sch_get_hierarchy
kicad_sch_get_netlist kicad_sch_get_items kicad_sch_get_symbols kicad_sch_get_labels
kicad_sch_create_items kicad_sch_update_items kicad_sch_place_symbol_from_library
kicad_get_pads kicad_get_items_by_net kicad_get_tracks kicad_get_vias
kicad_get_connected_items kicad_get_design_rules kicad_create_track_segments
kicad_create_via kicad_find_footprints kicad_sch_hit_test kicad_sch_export_png
kicad_lib_get_symbol kicad_get_netclass_for_nets kicad_import_netlist""".split()


def capture():
    exe, = (SOURCE / "win64").glob("*/kipilot-mcp.exe")
    requests = [
        dict(id=1, method="initialize", params=dict(protocolVersion="2025-06-18",
            capabilities={}, clientInfo=dict(name="schema-export", version="1"))),
        dict(method="notifications/initialized"),
        dict(id=2, method="tools/list", params={}),
    ]
    data = "".join(json.dumps(dict(jsonrpc="2.0", **r)) + "\n" for r in requests)
    result = subprocess.run([exe], input=data.encode(), stdout=subprocess.PIPE, timeout=60, check=True)
    result = {obj["id"]:obj["result"] for line in result.stdout.splitlines()
              if (obj:=json.loads(line)).get("id")}
    tools = {t["name"]:t for t in result[2]["tools"]}
    selected = [dict(type="function", function=dict(name=n, description=tools[n]["description"],
                    parameters=tools[n]["inputSchema"])) for n in sorted(NAMES)]
    HERE.mkdir(exist_ok=True)
    (HERE/"tools.json").write_text(json.dumps(selected, indent=2, ensure_ascii=False)+"\n", encoding="utf8")
    shutil.copyfile(SOURCE/"LICENSE", HERE/"LICENSE.txt")
    print(exe.parent.name, len(tools), "tools,", len(selected), "selected")


if __name__ == "__main__":
    capture()
