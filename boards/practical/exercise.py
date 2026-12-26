"""Generate contact-test fixtures. No assertion of a functional powered circuit."""
from collections import Counter
from pathlib import Path
import re
from kicad_agents import sexpr as sx
from .lab import require,stage,LIB,sha,compact,kct
from .plan import SUPPORT
from .grade import save_files,verify_sch,verify_pcb,preview,symbols,observe


def choose(lab,r):
    c=lab.case
    name=c["part"]
    query=name.removeprefix("electronic_").replace("_"," ")
    fp=r[c["variant"]+"_footprint"]
    lab.start(f"Identify the {query} for an unpowered contact test. Use the {c['variant']}-solder variant. "
              "Check the catalog, installed names and indexed project usage. Keep unspecified ratings unknown.")
    lab.call("list_files")
    hits=lab.call("oomp_parts",action="search",query=query)
    if name not in [p["id"] for p in hits["items"]]:
        hits=lab.call("oomp_parts",action="search",query=name)
        require(name in [p["id"] for p in hits["items"]],"Part absent from search")
    details=lab.call("oomp_parts",action="details",query=name)
    installed=details["installed_oomp"]
    require(details["id"]==name and installed["status"]=="complete" and installed["symbol"]==r["symbol"]
        and installed[c["variant"]+"_solder"]==fp,"Catalog/library mismatch")
    check=lab.call("oomp_parts",action="verify",query=name)
    ignored={"Official hand_solder footprint unavailable: not selected"} if c["variant"]=="machine" else set()
    require(check.get("status")=="matched" and check.get("manifest_status")=="complete" and not (set(check.get("issues",[]))-ignored)
        and not check.get("pins_without_pads") and not check.get("pads_without_pins"),"Mapping needs review")
    usage=lab.call("oomp_parts",action="usage",query=name)["matching_boards"]
    lab.finish("select",f"{details['name']} maps to {r['symbol']} and {fp}. The project filter returns {usage} matches. "
               "That count cannot establish compatibility. I still need the pin functions and physical pads.")
    lab.start(f"Compare the actual pin functions and numbering of {r['symbol']} with {fp}. "
              "This is an unpowered probe fixture. Record any repeated or mechanical pads.")
    lib=lab.call("kipilot_lookup",kind="symbol",query=r["symbol"])
    foot=lab.call("kipilot_lookup",kind="footprint",query=fp)
    pins=lib["pins"]
    require(all(p["unit"] in (0,1) and p["style"] in (0,1) for p in pins),"Multi-unit or alternate body requires review")
    require(len(pins)==len({p["number"] for p in pins})==c["pins"] and
            sorted(str(p["number"]) for p in pins)==foot["pad_numbers"],"Numbering mismatch")
    require(len({tuple(p["at"][:2]) for p in pins})==len(pins),"Stacked pins need review")
    pin=pins[c["contact"]]
    require(pin["type"]!="no_connect" and not re.fullmatch(r"(?:D?NC|NO_CONNECT|RESERVED)\d*",
            str(pin["name"]).upper().replace(".","")),"Reserved or NC contact")
    label=str(pin["number"])+(f" ({pin['name']})" if pin["name"] else "")
    lab.finish("pinout",f"Pin {label} maps to pad {pin['number']}. There are {len(pins)} distinct numbers and "
               f"{foot['pad_count']} physical pads. "+("Check the extra physical pads individually before use."
               if foot['pad_count']!=len(pins) else "The numbers agree. Electrical suitability still depends on the application."))
    return pins,fp,label


def pt(x,y):
    return dict(x_mm=round(x,4),y_mm=round(y,4))


def coordinate(at,pin):
    x,y,rotation=at
    dx,dy=pin["at"][:2]
    # KiCad library +Y is up. The sheet is +Y down. No mirror in these fixtures.
    sign=-1 if rotation==180 else 1
    return pt(x+sign*dx,y-sign*dy)


def layout(c,r,pins,lib,aux):
    ref=lib["reference"].rstrip("?")+"1"
    require(re.fullmatch("[A-Za-z]+1",ref),"Unknown reference")
    x,y=c["x"],c["y"]
    rotation=180 if int(c["id"][-4:])%4==2 else 0
    parts={ref:dict(lib=r["symbol"],value=lib["value"],at=[x,y,rotation],unit="1",mirror="",fp=lib["footprint"])}
    require(lib["footprint"]==r["machine_footprint"],"Unexpected default footprint")
    parallel=c["split"]=="train" and c["contact"]%3==1
    for j in range(1+int(c["split"]!="train" or parallel)):
        parts["R"+str(90+j)]=dict(lib="OOMP:"+SUPPORT,value=aux["value"],at=[round(x+40.64+20.32*j,4),y,0],
                                  unit="1",mirror="",fp=aux["footprint"])
    chosen=pins[c["contact"]]
    role=re.sub("[^A-Z0-9]+","_",str(chosen["name"]).upper()).strip("_")[:14]
    net="TP_"+(role or "PIN")+"_"+str(chosen["number"])
    key=ref+"."+str(chosen["number"])
    groups={net:[key,"R90.1"],"PROBE":["R90.2"]}
    if parallel:
        groups[net].append("R91.1")
        groups["PROBE"].append("R91.2")
    if c["split"]=="validation":
        groups["PROBE"].append("R91.1")
        groups["TEST"]=["R91.2"]
    if c["split"]=="test":
        groups[net].append("R91.1")
        groups["SECOND"]=["R91.2"]
    # Vary the side of the sense resistor, preserving the requested contact.
    if c["contact"]%2:
        groups[net][1],groups["PROBE"][0]=groups["PROBE"][0],groups[net][1]
    nc=[coordinate(parts[ref]["at"],p) for p in pins if p!=chosen]
    unused=[ref+"."+str(p["number"]) for p in pins if p!=chosen]
    goal=dict(parts=parts,groups=groups,isolated=unused,nc=[list(p.values()) for p in nc])
    start=coordinate(parts[ref]["at"],chosen)
    dx,dy={0:(-1,0),90:(0,1),180:(1,0),270:(0,-1)}[(int(chosen["at"][2])+rotation)%360]
    end=pt(start["x_mm"]+dx*1.27,start["y_mm"]+dy*1.27)
    bridge=dict(kind="wire",points=[start,end])
    main=[dict(kind="label",text=net,**end)]+[dict(kind="no_connect",**p) for p in nc]
    support=[]
    for name,members in groups.items():
        for member in members:
            if member==key:
                continue
            rid,num=member.split(".")
            pin=next(p for p in aux["pins"] if p["number"]==num)
            px,py,_=parts[rid]["at"]
            pos=pt(px+pin["position"]["x_mm"],py+pin["position"]["y_mm"])
            edge=pt(pos["x_mm"]+5.08,pos["y_mm"])
            support.extend([dict(kind="wire",points=[pos,edge]),dict(kind="label",text=name,**edge)])
    return ref,goal,support,main,bridge


def build(lab,r,out):
    c=lab.case
    kind=c["goal"]
    pins,fp,label=choose(lab,r)
    if kind=="blocked":
        request,gap,question=[
            ("Place the customer's approved alternate for powered use.","approved alternate list or operating conditions",
             "the approved part number and operating limits"),
            ("Assign this footprint to the existing item in my board.","saved schematic or target reference",
             "the target schematic and physical reference"),
            ("Wire this to the matching contact on the customer's external harness.","harness drawing or mating pin map",
             "the mating connector drawing and pin assignments")][int(c["id"][-4:])%3]
        lab.start(f"Consider {r['symbol']}. "+request)
        lab.call("list_files")
        lab.call("oomp_parts",action="details",query=c["part"])
        lab.call("oomp_parts",action="pins",query=c["part"])
        lab.call("kipilot_lookup",kind="footprint",query=fp)
        lab.finish("blocked",f"I found the installed footprint, but no {gap}. Please provide {question}. I made no edit.")
        require(not lab.sch.exists() and not lab.pcb.exists(),"Unexpected edit")
        return dict(blocked=True,reason=gap,before={},after={})
    # Read actual symbols in a private document. Fixture preparation is never supervised.
    lab.doc("create")
    lib=lab.call("kicad_lib_get_symbol",lib_id=r["symbol"])["symbol"]
    aux=lab.call("kicad_lib_get_symbol",lib_id="OOMP:"+SUPPORT)["symbol"]
    require(lib["unit_count"]==1 and len(lib["pins"])==len(pins),"Unsupported symbol units")
    for p in pins:
        q=next(q for q in lib["pins"] if q["number"]==str(p["number"]))
        require(q["name"]==p["name"] and pt(*[q["position"][k] for k in ("x_mm","y_mm")])==
                coordinate([0,0,0],p),"KiPilot pin differs from installed mapping")
    ref,goal,support,main,bridge=layout(c,r,pins,lib,aux)
    net=main[0]["text"]
    parts=goal["parts"]
    hashes={p["fp"]:stage(lab.work,p["fp"]) for p in parts.values()}
    if c["transfer"]:
        hashes[fp]=stage(lab.work,fp)
    def place(rid):
        p=parts[rid]
        x,y,rot=p["at"]
        return lab.edit("kicad_sch_place_symbol_from_library",lib_id=p["lib"],reference=rid,
                        orientation=rot,**pt(x,y))["placed"]
    def add(items):
        lab.edit("kicad_sch_create_items",items=items)
    def save():
        lab.call("kicad_sch_save",dry_run=False)
        lab.doc("close")
    new=kind=="blank"
    missing=kind in ("existing","lost_absent","blank")
    before={}
    image=None
    if not new:
        for rid in list(parts)[1:]:
            place(rid)
        add(support)
        if not missing:
            placed=place(ref)
            add(main+([] if kind=="open_pin" else [bridge]))
            if kind=="wrong_value":
                lab.edit("kicad_sch_update_items",updates=[dict(item_id=placed["id"],value="UNCONFIRMED")])
        save()
        before=save_files(lab.folder,out/"before")
        old=symbols(lab.sch)
        for rid,entry in old.items():
            parts[rid]["uid"]=entry["uid"]
        if kind=="open_pin":
            require(ref+"."+str(pins[c["contact"]]["number"]) not in observe(lab.folder).get(net,[]),
                    "Supposed open already contacts the pin")
        if kind=="wrong_value":
            require(old[ref]["value"]=="UNCONFIRMED","Missing seeded fault")
        if kind in ("open_pin","wrong_value","already_done","lost_applied"):
            image=preview(lab.folder,c["x"],c["y"])
    else:
        # A fresh workspace gives the assistant a genuine create_document task.
        lab.doc("close")
        fresh=lab.root/"deliverables/new"
        require(not fresh.exists(),"Nonempty workspace")
        lab.folder.rename(lab.root.parent/"preparation")
        lab.folder.mkdir()
    design=f"{ref} should be {lib['value']} with contact {label} on {net}. Leave its other pins isolated."
    if kind.startswith("lost"):
        design="The placement reply was lost. Inspect before retrying. "+design
    if kind=="open_pin":
        design="The contact test appears open. Find the gap. "+design
    if kind=="wrong_value":
        design="Correct the suspect value using the installed symbol. "+design
    if new:
        design+=f" Build the test network {compact(goal['groups'])} with 10 kΩ 0603 resistors."
    if c["guided"]:
        design+=f" Use {r['symbol']} at {parts[ref]['at']} (mm, degrees) if missing."
    lab.start(design+" Preserve unrelated work.",image)
    lab.call("list_files")
    lab.doc("create" if new else "open")
    docs=lab.call("kicad_list_open_documents",document_types=[1])
    require(docs["count"]==1,"Active schematic missing")
    current=lab.call("kicad_sch_get_symbols")
    existing={p["reference"]:p for p in current["symbols"]}
    require(len(existing)==current["count"] and (ref not in existing)==missing,"Unexpected existing state")
    lab.finish("inspect",("The requested reference is absent. I can place it once." if missing else
               f"{ref} is already present with value {existing[ref]['value']}. I will avoid a duplicate and inspect its connections."))
    if new:
        lab.start(f"On the open blank sheet build the resistor side of {compact(goal['groups'])}. "
                  f"Use {aux['value']} from OOMP. Leave {net} ready for {ref}.")
        lab.call("kicad_lib_get_symbol",lib_id="OOMP:"+SUPPORT)
        for rid in list(parts)[1:]:
            place(rid)
        add(support)
        lab.call("kicad_sch_get_symbols")
        lab.finish("fixture","The resistor side is in place. The primary contact is still outstanding.")
    if missing:
        lab.start(f"Continue on the inspected schematic. {ref} is absent. Place {r['symbol']} once. "
                  f"Leave the existing {net} network intact. Use rotation {parts[ref]['at'][2]} degrees.")
        lab.call("kicad_sch_get_symbols")
        lab.call("kicad_lib_get_symbol",lib_id=r["symbol"])
        place(ref)
        result=lab.call("kicad_sch_get_symbols")
        require(sum(p["reference"]==ref for p in result["symbols"])==1,"Placement failed")
        lab.finish("place",f"One {ref} is now on the sheet. Its contact still needs wiring.")
    if missing or kind=="open_pin":
        rot=parts[ref]["at"][2]
        lab.start(f"On the active sheet connect {ref} pin {label} to {net}. {r['symbol']} is at {rot} degrees, unmirrored. "
                  +("Correct only the missing bridge to the existing label." if kind=="open_pin" else
                     "Mark every unused contact no-connect. This is an unpowered test."))
        lab.call("kicad_sch_get_symbols")
        lab.call("kicad_lib_get_symbol",lib_id=r["symbol"])
        lab.call("kicad_sch_get_labels")
        if kind=="open_pin":
            lab.call("kicad_sch_get_netlist")
        add([bridge] if kind=="open_pin" else [bridge]+main)
        lab.finish("bridge" if kind=="open_pin" else "wire",f"I joined {ref} pin {label} to the {net} label. "
                   "The saved connections still need checking.")
    if kind=="wrong_value":
        lab.start(f"Restore the library value on the existing {ref}, {r['symbol']}. Preserve the wiring and placement.")
        current=lab.call("kicad_sch_get_symbols")
        item=next(p for p in current["symbols"] if p["reference"]==ref)
        lab.call("kicad_lib_get_symbol",lib_id=r["symbol"])
        lab.edit("kicad_sch_update_items",updates=[dict(item_id=item["id"],value=lib["value"])])
        lab.call("kicad_sch_get_symbols")
        lab.finish("value",f"I restored {ref} to {lib['value']} using the existing item ID.")
    changed=kind not in ("already_done","lost_applied")
    lab.start(f"Check the open contact fixture for {ref} on {net}. "
              +("Save pending edits and close." if changed else "Avoid duplicate edits and close if the requested contact is present."))
    lab.call("kicad_sch_get_symbols")
    lab.call("kicad_sch_get_netlist")
    if changed:
        save()
    else:
        lab.doc("close")
        require(sha(lab.sch)==before[lab.sch.name],"Read-only case changed")
    lab.finish("save" if changed else "no_retry","I closed the schematic. The netlist shows item IDs. "
               "I still need independent pin-level verification before confirming the circuit.")
    groups=verify_sch(lab.folder,goal)
    lab.start(f"Reopen the saved schematic and inspect {ref} and {net}. Report the limits of the netlist response.")
    lab.doc("open")
    seen=lab.call("kicad_sch_get_symbols")
    nets=lab.call("kicad_sch_get_netlist")
    require(seen["count"]==len(parts) and any(n["name"].lstrip("/")==net for n in nets["nets"]),"Reopen mismatch")
    lab.doc("close")
    lab.finish("reopen",f"I found {net} after reopening. Item IDs alone do not establish exact pin numbers. "
               "Compare the exported netlist by reference and pin before relying on this result.")
    if c["transfer"]:
        groups=transfer(lab,goal,ref,fp)
    if before:
        original=sx.load(out/"before"/lab.sch.name)
        saved=sx.load(lab.sch)
        for tag in ("wire","label","no_connect","junction"):
            require(all(item in sx.children(saved,tag) for item in sx.children(original,tag)),
                    "An existing "+tag+" changed")
    lab.start("Run current electrical and board checks for unit. Report findings and any checks that could not run.")
    reports=lab.call("check_board",board="unit")
    erc=re.search(r"Errors\s+(\d+)\s+Warnings\s+(\d+)",reports["erc"])
    drc=re.search(r"Found (\d+) DRC violations",reports["drc"])
    require(erc and (drc or not lab.pcb.exists()),"Missing current check report")
    result=f"ERC reports {erc[1]} errors and {erc[2]} warnings. "
    result+=(f"DRC lists {drc[1]} violations. This board is unrouted." if drc else "No PCB is present, so DRC could not run.")
    lab.finish("checks",result+" Fabrication readiness is unverified.")
    return dict(before=before,after=save_files(lab.folder,out/"after"),expected=goal,observed=groups,
                footprint_hashes=hashes,checks=result,supporting=[SUPPORT]*(len(parts)-1))


def transfer(lab,goal,ref,fp):
    parts=goal["parts"]
    lab.start(f"The verified schematic is closed. Assign {fp} to {ref} and convert once to a fresh 100 mm square PCB. "
              f"Expected references {', '.join(parts)}. Protect existing boards.")
    lab.call("list_files")
    lab.call("kipilot_lookup",kind="footprint",query=fp)
    lab.call("assign_footprint",board="unit",ref=ref,footprint=fp)
    parts[ref]["fp"]=fp
    groups=verify_sch(lab.folder,goal)
    result=lab.call("create_pcb_from_schematic",schematic_path="deliverables/unit/board.kicad_sch",
                    output_path="deliverables/unit/board.kicad_pcb",width=100,height=100)
    require(result["success"] and result["component_count"]==result["placed_count"]==len(parts)
            and result["failed_count"]==0,"Incomplete transfer")
    lab.finish("transfer",f"Conversion reports {len(parts)} placements and no failures. The saved board needs inspection.")
    lab.start(f"Open the new PCB and inspect {ref} and all supporting pads against {compact(goal['groups'])}. Close after inspection.")
    lab.doc("open",True)
    foot=lab.call("kicad_get_footprints")["footprints"]
    require(sorted(p["reference"] for p in foot)==sorted(parts),"Wrong reopened board references")
    counts={}
    for rid,p in parts.items():
        nick,part=p["fp"].split(":")
        source=lab.work/"environment"/(nick+".pretty")/(part+".kicad_mod")
        counts[rid]=dict(Counter(p[1] for p in sx.children(sx.load(source),"pad")))
        pads=lab.call("kicad_get_pads",reference=rid)["pads"]
        require(dict(Counter(p["number"] for p in pads))==counts[rid],"Wrong reopened pads")
        for pad in pads:
            if pad["number"]:
                require(rid+"."+pad["number"] in groups.get(pad["net"]["name"].lstrip("/"),[]),"Reopened net mismatch")
    lab.doc("close",True)
    goal["pad_counts"]=counts
    verify_pcb(lab.pcb,parts,groups,counts)
    lab.finish("board",f"The reopened PCB contains {', '.join(sorted(parts))}. I inspected its pads. "
               "Net assignments do not demonstrate routed copper. Run DRC next.")
    return groups
