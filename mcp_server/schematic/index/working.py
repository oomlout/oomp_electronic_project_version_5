"""Compact circuit search terms from verified saved KiCad evidence."""
import json

from mcp_server.schematic.working import cache_key, cli, folder, read_file
from mcp_server.storage.working import checked, read_json


def metadata(base, include_terms=False):
    name, files = cli.inputs(base)
    result = dict(has_schematic=bool(files), schematic_cached=False, sheets=None,
                  schematic_symbols=None, schematic_nets=None)
    if include_terms:
        result.update(_symbols=[], _signals=[], _pins=[])
    if not files:
        return result
    dest = folder(base)
    manifest = read_json(checked(dest,"manifest.json"),{})
    if not all(manifest.get(k)==v for k,v in cache_key(name,files).items()):
        return result
    if not all(checked(dest,n).is_file() for n in ("netlist.json","sheets.pdf")):
        return result
    counts = manifest["counts"]
    result.update(schematic_cached=True,sheets=counts["sheets"],schematic_symbols=counts["symbols"],
                  schematic_nets=counts["nets"])
    if include_terms:
        report = json.loads(read_file(dest,manifest,"netlist.json"))
        result["_symbols"] = sorted({s[k] for s in report["symbols"] for k in ("value","symbol") if s[k]})
        result["_signals"] = [n["net"] for n in report["nets"]]
        result["_pins"] = sorted({p[k] for s in report["symbols"] for p in s["pins"]
                                  for k in ("name","function") if p.get(k)})
    return result
