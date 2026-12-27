"""Board-level services shared by MCP, the shell and the local web interface."""
from mcp_server.catalog.working import brief, definition, resolve
from mcp_server.storage.working import assets, board_dir, checked, design, read_json
from mcp_server.routing.working import routing
from mcp_server.images.working import ART, layers, prepare, image_key, active_layers


def identify(identifier):
    row = resolve(identifier)
    return row,board_dir(row["id"])


def view(row, names):
    base = board_dir(row["id"])
    report,_ = routing(base)
    result = prepare(base,report,names)
    return {name:dict(**item, uri=f"oomp-project://image/{row['id']}/{name}",
                      url=f"/image/{row['id']}/{name}") for name,item in result.items()}


def inspect(identifier):
    from mcp_server.schematic.index.working import metadata
    row,base = identify(identifier)
    info = definition(row["id"])
    report,_ = routing(base)
    cad = info.get("cad",{})
    available = [name for name,relative in ART.items() if checked(base,"presentation",relative).is_file()]
    cache = read_json(checked(assets(base),"layers.json"),{})
    cached = active_layers(cache, image_key(design(base), report, info))
    return dict(board={**brief(row),**metadata(base)}, classification_evidence=row["_evidence"],complexity_points=row["_points"],
                repository=info.get("project_github_url"),upstream_ref=info.get("project_git_ref"),
                source_file=info.get("project_file_path"),holder_id=info.get("holder_id"),
                board_folder=str(base.parent), normalized=str(base), routing=report["summary"],
                layers=layers(report), cached_layers=list(cached), presentation_images=available,
                empty_layers=[name for name, entry in cached.items() if entry.get("empty")],
                pcb_sha256=report["pcb_sha256"], definition_matches_pcb=cad.get("pcb_sha256")==report["pcb_sha256"],
                outline_status=cad.get("status"), warnings=report["warnings"], method=report["method"])


def project(identifier):
    row,base = identify(identifier)
    pcb = design(base)
    pro = pcb.with_suffix(".kicad_pro")
    config = read_json(checked(pcb.parent,pro.name),{})
    settings = config.get("board",{}).get("design_settings",{})
    nets = config.get("net_settings",{})
    files = {}
    for variant in ("original_converted","oomp","original"):
        paths = [checked(base,variant,"working"+ext) for ext in (".kicad_pro",".kicad_sch",".kicad_pcb",".kicad_dru")]
        files[variant] = [str(p) for p in paths if p.is_file()]
    return dict(id=row["id"], inspected_pcb=str(pcb),project_available=pro.is_file(),files=files,
                routing_source=pcb.parent.name, rules=settings.get("rules"),track_widths_mm=settings.get("track_widths"),
                via_dimensions=settings.get("via_dimensions"),net_classes=nets.get("classes"),
                netclass_patterns=nets.get("netclass_patterns"),custom_rules=pcb.with_suffix(".kicad_dru").is_file(),
                note="Saved project settings. Imported defaults may differ from fabrication requirements. "
                     "Custom rule expressions are not evaluated.")
