"""Schematic and navigation tasks. Never use an intact PDF for a missing wire or value."""
from collections import defaultdict
import random
from .protocol import compact, point, row
from .views import crop, wire_image


def context(board, pdf, ref):
    places=board.symbols[ref]["placements"]
    if len(places)==1 and len(places[0]["at_mm"])==2:
        return crop(pdf,places[0])


def exercises(b,pdf,cap):
    rng=random.Random(b.meta["schematic_sha256"])
    refs=sorted(b.symbols)
    rng.shuffle(refs)
    def make(*args,**kw):
        return row(b.meta,*args,**kw)
    limit=cap
    for ref in refs:
        s=b.symbols[ref]
        if not s["value"] or not s["placements"] or len(s["placements"])!=1:
            continue
        view=context(b,pdf,ref) if limit%3==0 else None
        data=dict(reference=ref,value=s["value"],position=point(s["placements"][0]["at_mm"]))
        yield make("schematic_understanding","symbol_value",1,
            f"Check the active sheet for {ref}. Report its exact symbol value, preserving the units.",
            s["value"],reads=[("kicad_sch_get_symbols",{},dict(symbols=[data]))],images=[view])
        limit-=1
        if not limit:
            break
    nets=sorted(b.nets)
    rng.shuffle(nets)
    limit=cap
    for n in nets:
        pins=sorted(b.nets[n])
        if not 2<=len(pins)<=8:
            continue
        ref,num=pins[0]
        candidates=[(name,sorted(b.nets[name])) for name in nets
                    if name!=n and len(b.nets[name])<=8 and any(r==ref for r,p in b.nets[name])][:3]
        candidates.append((n,pins))
        rng.shuffle(candidates)
        prompt=(f"From this schematic terminal extract, which other pins share {ref} pin {num}? "
                "Give the net and all peers. "+compact(candidates))
        peers=", ".join(f"{r} pin {p}" for r,p in pins[1:])
        yield make("schematic_understanding","trace_signal",2,prompt,f"{n} connects to {peers}.",
                   images=[context(b,pdf,ref)] if limit%4==0 else [])
        limit-=1
        if not limit:
            break
    if b.meta["scope"]=="project":
        yield from restore(b,rng,cap)
    for ref in refs[:min(3,cap)]:
        yield make("kipilot_workflows","find_part",1,f"Locate footprint {ref} on the board by reference.",
                   ("kicad_find_footprints",dict(reference=ref)))
    for name in sorted(b.pcb)[:min(3,cap)]:
        if name:
            yield make("kipilot_workflows","net_class",1,
                f"Look up the net class assigned to board net {name}.",("kicad_get_netclass_for_nets",dict(net_names=[name])))
    for ref in refs:
        lib=b.symbols[ref]["symbol"]
        if ":" in lib:
            yield make("kipilot_workflows","library",1,
                f"Request library details for {lib} before placing another copy of {ref}.",
                ("kicad_lib_get_symbol",dict(lib_id=lib)))
            break
    for prompt,tool,args in [
        ("Which KiCad documents are open? Start by listing them.","kicad_list_open_documents",{}),
        ("Discover sheet paths before editing the schematic.","kicad_sch_get_hierarchy",{}),
        ("Retrieve the active schematic's net membership and sheet item IDs.","kicad_sch_get_netlist",{}),
        ("Check the board's design constraints before routing.","kicad_get_design_rules",{}),
        ("Inspect wire items on this sheet.","kicad_sch_get_items",dict(kinds=["wire"])),
    ]:
        # Reserve generic prompts once across the corpus, in training only.
        if b.meta.get("intro"):
            yield make("kipilot_workflows","inspect",1,prompt,(tool,args))


def restore(b,rng,cap):
    values=wcount=0
    for sheet,wires,ids in b.sheets():
        page=sheet["page"]
        refs=sorted(ids)
        rng.shuffle(refs)
        for ref in refs:
            if values>=cap:
                break
            s=b.symbols[ref]
            if len(s["placements"])!=1 or not s["value"] or s["pages"]!=[page]:
                continue
            pos=s["placements"][0]["at_mm"]
            if len(pos)!=2:
                continue
            excerpt=[dict(id=ids[r],reference=r,value="" if r==ref else b.symbols[r]["value"])
                     for r in [ref]+[x for x in refs if x!=ref][:3]]
            rng.shuffle(excerpt)
            prompt=(f"On active sheet {page}, restore the missing value on {ref} from the parts list. "
                    "Find its item ID first. Parts list "+compact({r["reference"]:b.symbols[r["reference"]]["value"] for r in excerpt}))
            yield row(b.meta,"schematic_reconstruction","restore_value",2,prompt,
                      ("kicad_sch_update_items",dict(updates=[dict(item_id=ids[ref],value=s["value"])],dry_run=True)),
                      reads=[("kicad_sch_get_symbols",{},dict(symbols=excerpt))],check=dict(sheet=page,reference=ref))
            values+=1
        joins=defaultdict(list)
        for edge in wires:
            for p in edge:
                joins[p].append(edge)
        rng.shuffle(wires)
        for edge in wires:
            if wcount>=cap:
                break
            a,z=edge
            if a[0]!=z[0] and a[1]!=z[1]:
                continue
            if len(joins[a])>2 or len(joins[z])>2 or joins[a].count(edge)>1:
                continue
            removed=[edge]
            if wcount%3==1 and len(joins[z])==2:
                other=next(w for w in joins[z] if w!=edge)
                end=next(p for p in other if p!=z)
                if end!=a and a[0]!=end[0] and a[1]!=end[1]:
                    removed.append(other)
                    z=end
            direction="horizontal" if edge[0][1]==edge[1][1] else "vertical"
            instruction=("one straight wire" if len(removed)==1 else f"one right-angle bend, {direction} first from A")
            prompt=(f"Repair the missing wire on active sheet {page} using {instruction}. "
                    f"Sheet positions in mm are A {a} and B {z}.")
            items=[dict(kind="wire",points=[point(p) for p in wire]) for wire in removed]
            yield row(b.meta,"schematic_reconstruction","wire_bend" if len(removed)>1 else "wire_gap",
                      1+len(removed),prompt,("kicad_sch_create_items",dict(items=items,dry_run=True)),
                      images=[wire_image(wires,removed,[a,z])],check=dict(sheet=page,original=removed))
            wcount+=1
        if values>=cap and wcount>=cap:
            break
