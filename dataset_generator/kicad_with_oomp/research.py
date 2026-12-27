"""Join confirmed OOMP designators with parts and measured copper on pinned designs."""
import base64
from io import BytesIO
import math
import random

from PIL import Image
from dataset_generator.views import png
from .dialogue import PART,BOARD,KI,conversation,pick,step,key
from .evidence import NoRecord
from .layout import xy
from .parts import component


def excerpt(server,tool,args,result,items):
    return step(server,tool,args,dict(**pick(result,"id","total","scope","source_sha256","pcb_sha256","status","next_offset"),
                                       items=items))


def annotate(e,meta,ref,part,look,components,pads,observed,known,report):
    bid=meta["board_id"]
    cid=part["id"]
    def row(task,q,steps,target,subset="reference_research"):
        return conversation(meta,subset,task,q,steps,target)
    yield row("resolve_board_part",f"Identify {ref} on {bid}. Resolve its accepted OOMP match and give the catalogue name.",
              [components,look],f"{ref} maps to {cid} ({part.get('name',cid)}). The match does not establish the exact part purchased.")
    variant=dict(identifier=cid,variant="machine_solder")
    v=e.get(PART,"verify_kicad",**variant)
    checked=step(PART,"verify_kicad",variant,pick(v,"status","manifest_status","references","pins_without_pads","pads_without_pins"))
    lib=(v.get("references") or {}).get("machine_solder")
    if lib and v.get("status")=="matched":
        yield row("reference_to_library",f"Find the part at {ref} on {bid}. Resolve the OOMP code, check the machine-solder mapping "
                  "and request the corresponding footprint from my KiCad library for review.",
                  [components,look,checked],(KI+"__kicad_lib_get_footprint",dict(lib_id=lib)),"engineering_workflows")
        symbol=v["references"].get("symbol")
        if symbol and ref and ref[0].isalpha() and ref.isalnum():
            rng=random.Random(key([bid,ref,"sheet"]))
            x,y=[round(1.27*rng.randint(24,100),2) for _ in range(2)]
            yield row("reference_to_sheet",f"Use {bid} {ref} as a reference. Resolve its catalogue part and check the machine-solder mapping. "
                f"On my empty practice sheet preview its mapped symbol as {ref} at ({x}, {y}) mm, subject to local library availability.",
                [components,look,checked],(KI+"__kicad_sch_place_symbol_from_library",
                dict(lib_id=symbol,reference=ref,x_mm=x,y_mm=y,dry_run=True)),"engineering_workflows")
    if not pads:
        return
    pin=pads[0]["number"]
    net=pads[0]["net"]
    yield row("board_pad",f"Read {bid} pad {ref}.{pin}. Give its board position and assigned net.",[observed],
              f"{ref}.{pin} is at {pads[0]['position']} mm, Y down. "+(f"Assigned net: {net}." if net else "No net is assigned."))
    args=dict(identifier=bid,reference=ref)
    try:
        sch=e.get(BOARD,"get_schematic_circuit",**args)
    except NoRecord:
        report["missing_schematic_reference"]+=1
        return
    if sch.get("source_sha256")!=meta["schematic_sha256"]:
        report["stale_schematic"]+=1
        return
    entries=sch.get("items",[])
    by_pin={str(x.get("pin")):x for x in entries}
    q=dict(identifier=cid)
    pins=e.get(PART,"get_pinout",**q)
    names={str(p.get("number")):p.get("name") for p in pins.get("pins",[])}
    candidates=sorted((p for p in pads if str(p["number"]) in by_pin and names.get(str(p["number"]))),
        key=lambda p: (str(by_pin[str(p["number"])].get("name")).casefold()==str(names[str(p["number"])]).casefold(),p["number"]))
    if candidates:
        p=candidates[0]
        num=str(p["number"])
        s=by_pin[num]
        name=names[num]
        if s.get("name") and sum(str(x.get("pin"))==num for x in entries)==1 and sum(str(x["number"])==num for x in pins["pins"])==1:
            sch_call=excerpt(BOARD,"get_schematic_circuit",args,sch,[pick(s,"pin","net","name","function","electrical_type")])
            pin_call=step(PART,"get_pinout",q,dict(id=cid,pins=[x for x in pins["pins"] if str(x["number"])==num]))
            same=str(name).casefold()==str(s["name"]).casefold()
            yield row("pin_labels_agree" if same else "pin_labels_differ",
                f"Check {bid} {ref} pin {num}. Compare its imported schematic label to the accepted component's catalogue label.",
                [components,sch_call,pin_call],f"The schematic says {s['name']} and OOMP says {name}. "+
                ("The labels agree ignoring case. Check electrical function separately." if same else
                 "The labels differ. Review aliases and the manufacturer's package pin table before wiring. A name difference alone does not prove a fault."))
    if len(entries)==2 and all(x.get("net") for x in entries):
        obs=excerpt(BOARD,"get_schematic_circuit",args,sch,[pick(x,"pin","net","name") for x in entries])
        yield row("passive_context",f"Which nets does the two-terminal part {ref} span on the schematic for {bid}?",[obs],
                  " and ".join(str(x["net"]) for x in entries)+". Determine the part's function from the surrounding circuit.")
        net=entries[0]["net"]
        cmpq=dict(identifier=bid,net=net)
        paired=e.get(BOARD,"compare_schematic_pcb",**cmpq)
        matched=next((x for x in paired["items"] if x["net"]==net),None)
        if matched:
            data=pick(matched,"net","status","pcb_nets","missing_count","extra_count","unassigned_count")
            compare=excerpt(BOARD,"compare_schematic_pcb",cmpq,paired,[data])
            yield row("schematic_to_copper",f"Read {ref}'s schematic context on {bid}. Check whether {net} maps to a single board net.",
                      [obs,compare],f"Comparison status: {data['status']}. PCB nets: {', '.join(data['pcb_nets']) or 'none'}. "
                      "This compares terminal assignments. Routed continuity needs a separate check.")


def place_seed(ref,pads):
    if len(pads)!=2 or not all(p.get("position") and p.get("size") and p.get("number") for p in pads):
        return
    a,b=pads
    dx,dy=[(n-m)/2 for n,m in zip(a["position"],b["position"])]
    span=math.hypot(dx,dy)
    if not .25<span<6 or a["number"]==b["number"]:
        return
    return dict(ref=ref,number=a["number"],offset=xy(dx,dy),
        radius=round(span+max(math.hypot(*p["size"]) for p in pads)/2+.25,3))


def board_examples(e,meta,known,limits,report,place,route):
    bid=meta["board_id"]
    q=dict(identifier=bid)
    board=e.get(BOARD,"get_board",**q)
    if board.get("pcb_sha256")!=meta["pcb_sha256"] or board["board"]["id"]!=bid:
        report["stale_pcb"]+=1
        return
    title=board["board"]["title"]
    get_board=step(BOARD,"get_board",q,dict(board=pick(board["board"],"id","title","components","matched","routed_layers"),
        **pick(board,"pcb_sha256","repository","upstream_ref")))
    def row(task,prompt,reads,target,subset="reference_research",image=None):
        return conversation(meta,subset,task,prompt,reads,target,image=image)
    layers=board["board"].get("routed_layers",[])
    yield row("design_source",f"Identify the source repository and routed layers for {bid}.",
              [get_board],f"{board.get('repository')}. Layers with recorded routes: {', '.join(layers) or 'none reported'}.","mcp_discovery")
    pinq=dict(q,limit=6)
    contacts=e.get(BOARD,"get_pinout",**pinq)
    for terminal in contacts.get("items",[])[:2]:
        if not terminal.get("reference") or not terminal.get("pin") or not terminal.get("net"):
            continue
        contact=step(BOARD,"get_pinout",pinq,{**pick(contacts,"coordinates","id","note"),"items":[terminal]})
        yield row("board_contact",f"Use the project pinout to identify the recorded net on {bid} connector "
                  f"{terminal['reference']} pin {terminal['pin']}.",[contact],
                  f"The recorded board net is {terminal['net']}. Verify the physical connector and inferred function on the hardware.",
                  "mcp_discovery")
    if limits.images:
        layer=next((x for x in layers if x in board.get("cached_layers",[]) and x not in board.get("empty_layers",[])),None)
        if layer:
            imgq=dict(q,layer=layer)
            try:
                raw=e.get(BOARD,"get_board_image",**imgq)
                with Image.open(BytesIO(base64.b64decode(raw["png"],validate=True))) as im:
                    im.thumbnail((832,640))
                    image=png(im.convert("RGB"))
                yield row("layer_retrieval",f"The attached saved board view is from {bid}. Find its source and request its {layer} plot for closer inspection.",
                      [get_board],(BOARD+"__get_board_image",imgq),image=image)
            except NoRecord:
                report["image_unavailable"]+=1
    selected=[]
    for args,result in e.pages(BOARD,"get_components",identifier=bid):
        for item in result["items"]:
            ref=item["reference"]
            obs=excerpt(BOARD,"get_components",args,result,[pick(item,"reference","value","footprint","side","status","oomp_id")])
            if item.get("status")=="matched" and item.get("oomp_id") and ref:
                selected.append((item,obs))
            elif ref and not any(v[0].get("status")!="matched" for v in selected):
                selected.append((item,obs))
        if len(selected)>limits.parts_per_board*4:
            break
    rng=random.Random(key(bid))
    rng.shuffle(selected)
    # Reserve room for a mixture of active parts and two-pad parts on busy boards.
    active=[x for x in selected if x[0]["reference"].startswith(("U","IC"))][:2]
    selected=active+sorted([x for x in selected if x not in active],
                           key=lambda x:not x[0]["reference"].startswith(("C","R")))
    matched=0
    for item,obs in selected:
        ref=item["reference"]
        cid=item.get("oomp_id")
        if item["status"]!="matched" or not cid:
            yield row("unverified_match",f"Does the inventory confirm an OOMP part for {ref} on {bid}?",[obs],
                "No accepted match is shown. Check the schematic value, package and pin mapping before using a candidate.")
            continue
        if matched>=limits.parts_per_board:
            continue
        part,look=component(e,cid)
        if not part or part["id"]!=cid:
            report["unresolved_part"]+=1
            continue
        matched+=1
        args=dict(identifier=bid,reference=ref,limit=20)
        try:
            result=e.get(BOARD,"get_connections",**args)
        except NoRecord:
            report["missing_pad"]+=1
            continue
        pads=[d["pad"] for d in result["items"] if d.get("pad",{}).get("number")]
        conn=excerpt(BOARD,"get_connections",args,result,[dict(pad=pick(p,"reference","number","position","net","layers")) for p in pads[:3]])
        if not result["next_offset"] and len(result["items"])==2:
            spec=place_seed(ref,pads)
            if spec:
                place.append((spec,obs))
        yield from annotate(e,meta,ref,part,look,obs,pads,conn,known,report)
        usageq=dict(identifier=cid,limit=10)
        used=e.get(PART,"where_used",**usageq)
        linked=next((u for u in used.get("items",[]) if u["project_id"]==bid and ref in (u.get("references") or [])),None)
        if linked:
            usage=excerpt(PART,"where_used",usageq,used,[pick(linked,"project_id","references","quantity")])
            code=part.get("short_code") or cid
            alias,first=component(e,code)
            if alias and alias["id"]==cid:
                yield row("usage_bridge",f"Resolve {code}. Check its recorded usage on {title} at {ref}, confirm the match from the board inventory "
                    "and ask KiCad to inspect that reference on my open copy.",
                    [first,usage,obs],(KI+"__kicad_find_footprints",dict(reference=ref)),"engineering_workflows")
        if matched<=2:
            searchq=dict(component=cid,limit=10)
            hits=e.get(BOARD,"search_boards",**searchq)
            hit=next((u for u in hits["items"] if u["id"]==bid),None)
            if hit:
                finding=excerpt(BOARD,"search_boards",searchq,hits,[pick(hit,"id","title","matched")])
                yield row("discover_reference",f"Search for {cid} in {title}. Confirm a reference designator from the inventory.",
                          [finding,obs],f"{bid} lists {ref} as a match for {cid}.","mcp_discovery")
        if matched<=2:
            other=next((u for u in used.get("items",[]) if u["project_id"] in known
                and known[u["project_id"]]["split"]==meta["split"]
                and known[u["project_id"]]["family"]!=meta["family"] and u.get("references")),None)
            if other:
                peer=other["project_id"]
                peerq=dict(identifier=peer,reference=other["references"][0])
                inventory=e.get(BOARD,"get_components",**peerq)
                match=next((x for x in inventory["items"] if x.get("oomp_id")==cid and x["status"]=="matched"),None)
                if match:
                    use=excerpt(PART,"where_used",usageq,used,[pick(other,"project_id","references","quantity")])
                    seen=excerpt(BOARD,"get_components",peerq,inventory,[pick(match,"reference","status","oomp_id","footprint")])
                    yield row("independent_reference",f"I am working on {bid}. Find a different design family using {cid}. "
                        "Confirm the match on the other board and report its footprint.",
                        [use,seen],f"{peer} uses {cid} at {match['reference']} with footprint {match['footprint']}. "
                        "Verify the footprint against the target package before reuse.")
    routing_q=dict(q,limit=50)
    overview=e.get(BOARD,"get_routing",**routing_q)
    if overview.get("pcb_sha256")!=meta["pcb_sha256"]:
        report["stale_route"]+=1
        return
    nets=[x for x in overview["items"] if x.get("net") and x["segments"]>0]
    nets.sort(key=lambda n:(not (2<=n['pads']<=8),n["segments"]))
    for netinfo in nets[:limits.nets_per_board]:
        net=netinfo["net"]
        listing=excerpt(BOARD,"get_routing",routing_q,overview,[netinfo])
        netq=dict(q,net=net,limit=50)
        details=e.get(BOARD,"get_net_route",**netq)
        segments=[v for v in details["items"] if v["kind"]=="segment" and v.get("layers")]
        view=step(BOARD,"get_net_route",netq,dict(**pick(details,"id","net_total","next_offset"),
            items=[pick(x,"kind","start","end","width","layers") for x in segments[:2]]))
        yield row("measure_saved_net",f"Find {net} on {bid}. Report total saved planar copper length and via count across all branches.",
                  [listing],f"{netinfo['length_mm']:.4f} mm and {netinfo['vias']} vias. This sums branches and excludes vertical travel.")
        if segments:
            sample=segments[0]
            layer=sample["layers"][0]
            width=sample["width"]
            if layer in ("F.Cu","B.Cu") and .05<=width<=1.5:
                route.append((dict(net=net,width=width,layer=layer),view))
            yield row("inspect_copper",f"Inspect a segment on {bid} net {net}. Which layer and width does the first shown segment use?",
                      [view],f"{layer}, {width} mm. Check local constraints before reusing that width.")
            yield row("compare_active",f"Inspect saved net {net} on {bid}, then query its copper in my active KiCad copy under the same net name.",
                      [view],(KI+"__kicad_get_items_by_net",dict(net_name=net)),"engineering_workflows")
        terminals=[x for x in details["items"] if x["kind"]=="pad" and x.get("reference") and x.get("number")]
        if len(terminals)<2:
            continue
        a=terminals[0]
        b=next((x for x in terminals if x["reference"]!=a["reference"]),None)
        if not b:
            continue
        measure=dict(q,net=net,from_ref=a["reference"],from_pad=str(a["number"]),to_ref=b["reference"],to_pad=str(b["number"]))
        try:
            result=e.get(BOARD,"measure_route",**measure)
        except NoRecord:
            report["unmeasurable"]+=1
            continue
        call=step(BOARD,"measure_route",measure,pick(result,"pcb_sha256","net","source","target","length_mm","via_count","status"))
        if result.get("status")=="found" and result.get("length_mm") is not None:
            answer=f"The saved planar endpoint graph gives {result['length_mm']:.4f} mm. Planes and vertical distances are excluded."
        else:
            answer="The saved graph does not resolve this path. Inspect pad areas, layer transitions and plane fills before diagnosing an open."
        yield row("point_path",f"Measure the saved {net} route from {a['reference']}.{a['number']} to {b['reference']}.{b['number']} on {bid}.",
                  [call],answer)
