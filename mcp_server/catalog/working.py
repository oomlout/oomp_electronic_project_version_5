"""A persistent search index. Only queried boards need their large geometry loaded."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from hashlib import md5
from pathlib import Path
import threading
import yaml

from mcp_server.classification import working as taxonomy
from mcp_server.routing.working import RECIPE
from mcp_server.schematic import working as schematic
from mcp_server.schematic.index import working as circuits
from mcp_server.storage.working import ROOT, assets, board_dir, checked, digest, encode, read_json, save

CACHE = ROOT/"build/mcp/catalog.json"
VERSION = digest(Path(__file__).read_bytes()+Path(taxonomy.__file__).read_bytes()+RECIPE.encode()
                 +Path(circuits.__file__).read_bytes()+schematic.RECIPE.encode())
_LOCK = threading.RLock()
_index = None
_errors = []


def definition(key):
    return yaml.load(checked(ROOT,"config","part_details",key,"working.yaml").read_bytes(),
                     Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))


def record(key):
    base = board_dir(key)
    info = definition(key)
    cad = info.get("cad",{})
    components = cad.get("components",[])
    route = read_json(checked(assets(base),"routing.json"),{})
    if route.get("recipe") != RECIPE or route.get("pcb_sha256") != cad.get("pcb_sha256"):
        route = {}
    measures = route.get("summary",{})
    group = taxonomy.classify(info, components)
    difficulty = taxonomy.complexity(len(components), measures)
    title = info.get("title") or info.get("project_board_name") or info["project_github_repository"]
    terms = sorted({str(c[field]) for c in components for field in ("value","oomp_id","footprint") if c.get(field)})
    return dict(id=key, short=md5(key.encode(),usedforsecurity=False).hexdigest()[:6], title=title,
                owner=info["project_github_user"], revision=info["project_version"],
                types=group["types"], type_source=group["source"], complexity=difficulty["level"],
                score=difficulty["score"], provisional=difficulty["provisional"],
                components=len(components), matched=sum(bool(c.get("oomp_id")) for c in components),
                connector_pads=len(cad.get("pins",[])), width_mm=cad.get("width"), height_mm=cad.get("height"),
                layer_count=measures.get("layer_count"), kicad_layer_count=measures.get("kicad_layer_count"),
                routed_layers=measures.get("routed_layers"), tracks=measures.get("tracks"),
                vias=measures.get("vias"), trace_length_mm=measures.get("trace_length_mm"),
                _terms=terms, _nets=[n["net"] for n in route.get("nets",[]) if n["net"]],
                _evidence=group["evidence"], _points=difficulty["points"],
                **circuits.metadata(base,include_terms=True))


def safe_record(key):
    try:
        return record(key)
    except Exception as exc:
        return dict(error=str(exc),id=key)


def persist():
    save(CACHE,encode(dict(version=VERSION,boards=list(_index.values()),errors=_errors)))


def refresh():
    global _index,_errors
    with _LOCK:
        keys = sorted(p.parent.name for p in (ROOT/"config/part_details").glob("*/working.yaml"))
        with ThreadPoolExecutor(max_workers=4) as pool:
            rows = list(pool.map(safe_record, keys))
        _errors = [r for r in rows if "error" in r]
        _index = {r["id"]:r for r in rows if "error" not in r}
        persist()
        return summary()


def records():
    global _index,_errors
    with _LOCK:
        if _index is None:
            saved = read_json(CACHE,{})
            if saved.get("version")==VERSION:
                _index = {r["id"]:r for r in saved["boards"]}
                _errors = saved["errors"]
            else:
                refresh()
        return _index


def brief(row):
    return {k:v for k,v in row.items() if not k.startswith("_")}


def resolve(identifier):
    rows = records()
    if identifier in rows:
        return rows[identifier]
    token = identifier.casefold().strip()
    found = [row for row in rows.values() if token in (row["title"].casefold(),row["short"])]
    if len(found) != 1:
        raise ValueError("Unknown or ambiguous board. Use the exact ID returned by search_boards.")
    return found[0]


def summary():
    rows = list(records().values())
    counts = Counter(t for r in rows for t in r["types"])
    return dict(boards=len(rows), types={t:counts[t] for t in sorted(set(taxonomy.TYPES)|counts.keys())},
                complexity=Counter(r["complexity"] for r in rows),
                with_schematic=sum(r["has_schematic"] for r in rows),
                indexed_schematics=sum(r["schematic_cached"] for r in rows),
                sheets=sum(r["sheets"] or 0 for r in rows),
                schematic_note="Symbol, net, pin and sheet filters use prepared schematic caches. Refresh after regeneration.",
                provisional=sum(r["provisional"] for r in rows), invalid=len(_errors), errors=_errors[:10],
                type_note="Overlapping tags. Inferred unless authored in mcp.types. Zero means no indexed example.",
                complexity_note="One point above each threshold: components 12/35/90, tracks 100/400/1200, "
                                "vias 10/50/160, copper layers 2/4/6. Bands start at 0/3/6/9. "
                                "Provisional boards use component count only.")


def search(query="", board_type="", complexity="", owner="", component="", net="", min_layers=None,
           max_layers=None, min_components=None, max_components=None, min_vias=None, max_vias=None,
           min_trace_mm=None, max_trace_mm=None, sort="relevance", current_only=False,
           has_schematic=None, schematic_symbol="", schematic_net="", schematic_pin="",
           min_sheets=None, min_symbols=None, max_symbols=None):
    norm = taxonomy.normal
    words = norm(query).split()
    category = norm(board_type).replace(" ","_").replace("analyser","analyzer")
    if complexity and complexity.lower() not in taxonomy.LEVELS:
        raise ValueError("Unknown complexity. See catalog_summary.")
    filters = [("sheets",min_sheets,None),("schematic_symbols",min_symbols,max_symbols),
               ("layer_count",min_layers,max_layers),("components",min_components,max_components),
               ("vias",min_vias,max_vias),("trace_length_mm",min_trace_mm,max_trace_mm)]
    for _,low,high in filters:
        if (low is not None and low<0) or (high is not None and high<0) or (low is not None and high is not None and low>high):
            raise ValueError("Invalid measurement range")
    results = []
    for row in records().values():
        if has_schematic is not None and row["has_schematic"]!=has_schematic:
            continue
        if any(term and not any(term.casefold() in value.casefold() for value in row[key])
               for term,key in ((schematic_symbol,"_symbols"),(schematic_net,"_signals"),(schematic_pin,"_pins"))):
            continue
        if current_only and row["revision"]!="current":
            continue
        if category and category not in row["types"]:
            continue
        if complexity and complexity.lower()!=row["complexity"]:
            continue
        if owner and norm(owner)!=norm(row["owner"]):
            continue
        if any((low is not None and (row[k] is None or row[k]<low)) or
               (high is not None and (row[k] is None or row[k]>high)) for k,low,high in filters):
            continue
        if component and not any(component.casefold() in t.casefold() for t in row["_terms"]):
            continue
        if net and not any(net.casefold() in n.casefold() for n in row["_nets"]):
            continue
        haystack = norm(" ".join([row["title"],row["id"],row["short"],*row["types"]]))
        if words and not all(w in haystack for w in words):
            continue
        results.append(brief(row))
    if sort=="relevance":
        results.sort(key=lambda r:(norm(r["title"])!=norm(query),-sum(w in norm(r["title"]) for w in words),
                                   r["revision"]!="current",len(r["title"]) if query else 0,r["id"]))
    else:
        key = sort.removeprefix("-")
        if key not in ("components","score","layer_count","vias","trace_length_mm","tracks","title",
                       "sheets","schematic_symbols","schematic_nets"):
            raise ValueError("Unknown sort key")
        results = sorted((r for r in results if r[key] is not None),key=lambda r:r[key],reverse=sort.startswith("-"))
    return results
