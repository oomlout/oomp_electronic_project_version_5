"""Read the saved KiCad board. Lengths are planar copper centrelines in mm."""
from collections import Counter, defaultdict
import gzip
import json
import math
import re
from pathlib import Path

from kicad_agents import pcb_copper, sexpr as sx
from kicad_agents.geometry import _circle_from_three_points
from mcp_server.storage.working import assets, checked, design, digest, encode, publish, read_json, save, writing

METHOD = ("Planar centreline sum of saved segments and circular arcs, including branches. "
          "Excludes vertical via distance, pad interiors and zone paths. Not an endpoint distance, "
          "connectivity test, delay or impedance estimate. Coordinates are KiCad mm, Y down.")
RECIPE = digest(b"".join(Path(p).read_bytes() for p in (__file__, pcb_copper.__file__, sx.__file__)))


def length(track):
    a, b = track["start"], track["end"]
    if track["kind"] == "segment":
        return math.dist(a, b)
    middle = track["mid"]
    circle = _circle_from_three_points(a, middle, b)
    if not circle:
        track["collinear"] = True
        return math.dist(a, middle) + math.dist(middle, b)
    (x, y), radius = circle
    start, mid, end = (math.atan2(p[1]-y, p[0]-x) for p in (a, middle, b))
    sweep = (end-start) % math.tau
    if (mid-start) % math.tau > sweep:
        sweep -= math.tau
    track.update(radius_mm=round(radius, 6), sweep_degrees=round(math.degrees(sweep), 6))
    return abs(sweep) * radius


def rounded(values):
    return {str(k): round(v, 6) for k,v in sorted(values.items())}


def normalise_layers(root):
    # KiCad 5 permitted custom names in place of F.Cu and B.Cu.
    aliases = {}
    for layer in (sx.child(root, "layers") or [])[1:]:
        if isinstance(layer,list) and layer[0] in ("0","31") and layer[2] in ("signal","power","mixed","jumper"):
            name = {"0":"F.Cu","31":"B.Cu"}[layer[0]]
            if layer[1] != name:
                aliases[layer[1]] = name
                layer[1] = name
    if aliases:
        def rename(node):
            if sx.tag(node) in ("layer","layers"):
                node[1:] = [aliases.get(x,x) if isinstance(x,str) else x for x in node[1:]]
            for item in node[1:]:
                if isinstance(item,list):
                    rename(item)
        rename(root)


def analyse(raw, eagle=b""):
    root = sx.loads(raw.decode("utf-8-sig"))
    if sx.tag(root) != "kicad_pcb":
        raise ValueError("Expected a KiCad PCB")
    normalise_layers(root)
    for module in sx.children(root, "module"):
        module[0] = "footprint"
    layers = [l[1] for l in (sx.child(root, "layers") or [])[1:] if isinstance(l,list)]
    # Measure routing without expanding dense zone-fill polygons into points.
    zones = []
    for zone in sx.children(root, "zone"):
        if sx.child(zone, "keepout") is not None:
            continue
        fills = sx.children(zone, "filled_polygon")
        zones.append((zone, len(fills)))
        for fill in fills:
            fill[:] = ["filled_polygon", *sx.children(fill, "layer")]
    copper = pcb_copper.extract_copper(root)
    features = defaultdict(list)
    by_layer, by_width, drills = Counter(), Counter(), Counter()
    for feature in copper["tracks"] + copper["vias"] + copper["pads"]:
        feature.pop("primitives", None)
        if feature["kind"] in ("arc","segment"):
            mm = length(feature)
            feature["length_mm"] = round(mm, 6)
            by_width[feature["width"]] += mm
            by_layer[feature["layers"][0]] += mm
        elif feature["kind"] == "via":
            drills[feature["drill"]] += 1
        features[feature["net"]].append(feature)
    codes = {str(n[1]):str(n[2]) for n in sx.children(root,"net") if len(n) >= 3}
    for zone, count in zones:
        net = pcb_copper.net_name(zone, codes)
        features[net].append(dict(kind="zone",net=net,layers=pcb_copper._layers(zone),
                                  saved_fill_polygons=count, uuid=sx.value(zone,"uuid") or sx.value(zone,"tstamp")))
    nets = []
    for name, items in features.items():
        counts = Counter(f["kind"] for f in items)
        traces = [f for f in items if "length_mm" in f]
        lengths = Counter()
        for t in traces:
            lengths[t["layers"][0]] += t["length_mm"]
        nets.append(dict(net=name, length_mm=round(sum(lengths.values()),6),
                         layers_mm=rounded(lengths), widths_mm=sorted({t["width"] for t in traces}),
                         segments=counts["segment"], arcs=counts["arc"], vias=counts["via"],
                         pads=counts["pad"], zones=counts["zone"]))
    nets.sort(key=lambda n:(-n["length_mm"], n["net"]))
    summary = dict(copper_layers=copper["layers"], layer_count=len(copper["layers"]),
                   trace_length_mm=round(sum(by_layer.values()),6), length_by_layer_mm=rounded(by_layer),
                   length_by_width_mm=rounded(by_width), via_drill_counts=rounded(drills),
                   tracks=len(copper["tracks"]), arcs=sum(n["arcs"] for n in nets),
                   vias=len(copper["vias"]), pads=len(copper["pads"]), zones=len(zones),
                   nets=sum(bool(n["net"]) for n in nets), footprints=len(sx.board_footprints(root)),
                   thickness_mm=sx.as_float(sx.value(sx.child(root,"general") or [],"thickness")) or None)
    summary["kicad_layer_count"] = len(copper["layers"])
    summary["routed_layers"] = sorted(by_layer)
    setup = re.search(rb'<param\s+name="layerSetup"\s+value="([^"]+)"',eagle)
    if setup:
        summary["eagle_layer_setup"] = setup[1].decode("ascii",errors="replace")
        count = len(set(re.findall(rb"\d+",setup[1])))
        if count != summary["kicad_layer_count"] and count >= 2:
            copper["warnings"].append(f"Eagle declares {count} layers. KiCad enables {summary['kicad_layer_count']}. "
                                      "Review the stack before reusing it.")
            if count >= len(by_layer):
                summary["layer_count"] = count
    elif eagle and len(copper["layers"]) > len(by_layer):
        copper["warnings"].append("Eagle stack unavailable. Enabled KiCad layers may include unused layers.")
    info = dict(kicad_format=sx.value(root, "version"), layers=layers, summary=summary,
                warnings=copper["warnings"], method=METHOD, nets=nets)
    return info,features


def routing(base, *, details=False, force=False):
    pcb = design(base)
    raw = pcb.read_bytes()
    original = checked(base,"original","working.brd")
    eagle = original.read_bytes() if original.is_file() else b""
    key = dict(source=pcb.relative_to(base).as_posix(), pcb_sha256=digest(raw), recipe=RECIPE,
               eagle_sha256=digest(eagle) if eagle else None)
    folder = assets(base)
    manifest = checked(folder,"routing_manifest.json")
    previous = read_json(manifest,{})
    files = previous.get("files",{})
    if not force and all(previous.get(k)==v for k,v in key.items()):
        wanted = ["routing.json"] + (["features.json.gz"] if details else [])
        cached = {}
        for name in wanted:
            path = checked(folder,name)
            if not path.is_file():
                break
            data = path.read_bytes()
            if digest(data) != files.get(name):
                raise ValueError(f"Edited or corrupt {name}. Review it before rebuilding.")
            cached[name] = data
        else:
            return json.loads(cached["routing.json"]), (json.loads(gzip.decompress(cached["features.json.gz"])) if details else None)
    with writing(base):
        previous = read_json(manifest,{})
        files = previous.get("files",{})
        report,features = analyse(raw,eagle)
        report.update(key)
        report["board_id"] = base.parent.name
        if digest(pcb.read_bytes()) != key["pcb_sha256"]:
            raise ValueError("PCB changed during extraction. Retry.")
        new = {}
        for name, data in [("routing.json",encode(report)),
                           ("features.json.gz",gzip.compress(encode(features), compresslevel=3, mtime=0))]:
            new[name] = publish(folder,name,data,files)
        save(manifest,encode(dict(**key, files=new)))
        return report, features if details else None
