"""Part-specific exercises use real catalogue responses with bounded field projections."""
from decimal import Decimal
from .dialogue import PART, BOARD, KI, conversation, pick, step, key

IDENTITY=("id","category","name","short_code","part_number_manufacturer","part_number_lcsc","parameters")
PARAMETERS=("capacitance","resistance","voltage","tolerance","package")
SAMPLE_IDS=("C14663","C1590","C1591","C1688","2LLNC","C17902","C1489",
            "electronic_sensor_accelerometer_lga_14_analog_devices_adxl345")


def component(e,identifier):
    q=dict(identifier=identifier)
    response=e.get(PART,"get_component",**q)
    if response.get("status")!="found":
        return None,step(PART,"get_component",q,pick(response,"status","total","candidates"))
    obj=response["component"]
    return obj,step(PART,"get_component",q,dict(status="found",component=pick(obj,*IDENTITY,"source","manufacturer")))


def identity(obj):
    params=obj.get("parameters") or {}
    spec=pick(params,"package","capacitance","resistance")
    family=key([obj.get("category"),spec] if len(spec)>1 else obj["id"])[:20]
    ix=int(family[:8],16)%10
    return dict(board_id=obj["id"],family="part-"+family,split=("train" if ix<8 else "validation" if ix==8 else "test"))


def summary(e):
    meta=dict(board_id="kw-catalog",family="kw-catalog",split="train")
    for server,kind,keys in ((PART,"component",["components","invalid"]),(BOARD,"project",["boards","indexed_schematics"])):
        data=pick(e.get(server,"catalog_summary"),*keys)
        yield conversation(meta,"mcp_discovery",kind+"_coverage",
            f"Check the {kind} index and report its current coverage.",[step(server,"catalog_summary",{},data)],
            ", ".join(f"{k} = {v}" for k,v in data.items())+".")
    _,bad=component(e,"OOMP_UNKNOWN_112")
    if bad[2]["status"]=="not_found":
        yield conversation(meta,"mcp_discovery","unknown_id","Find OOMP_UNKNOWN_112. Is that enough to choose a footprint?",
            [bad],"No matching part was found. Please provide a manufacturer part number or a package and value.")


def parameters(e,meta,c):
    params=c.get("parameters") or {}
    qty=next((k for k in ("capacitance","resistance") if isinstance(params.get(k),(float,int)) and params[k]>0),None)
    package=params.get("package")
    if not qty or not package or len(package)>65:
        return
    unit="F" if qty=="capacitance" else "ohm"
    value=format(Decimal(str(params[qty])),"f")
    number=value
    if qty=="capacitance":
        for exponent,prefix in [(6,"u"),(9,"n"),(12,"p")]:
            scaled=Decimal(value)*10**exponent
            if scaled>=1:
                number=f"{scaled.normalize():f}{prefix}F"
                break
    q={qty:number,"package":package,"limit":5}
    r=e.get(PART,"search_parameters",**q)
    if not r["items"] or c["id"]!=r["items"][0]["id"]:
        return
    show=[pick(x,*IDENTITY) for x in r["items"]]
    search=step(PART,"search_parameters",q,dict(items=show,**pick(r,"total","next_offset","units")))
    spec=f"{qty} {value} {unit}, package {package}"
    yield conversation(meta,"component_intelligence","numeric_search",
        f"Search for {spec}. Report the total and one canonical candidate.",[search],
        f"{r['total']} catalogue matches. One candidate is {c['id']}. Verify its ratings and footprint for the application.")
    if len(show)<2:
        return
    ids=[x["id"] for x in show[:2]]
    comp=e.get(PART,"compare_components",identifiers=ids)
    if any(v.get("status")!="found" for v in comp["columns"]):
        return
    details=pick(comp["rows"],*PARAMETERS)
    compare=step(PART,"compare_components",dict(identifiers=ids),dict(
        columns=[pick(col,"status","id") for col in comp["columns"]],rows=details))
    for k,prefer,units in (("voltage",max,"V"),("tolerance",min,"%")):
        values=details.get(k)
        if not values or not all(isinstance(v,(int,float)) for v in values) or values[0]==values[1]:
            continue
        v=prefer(values)
        yield conversation(meta,"component_intelligence","rank_candidates",
            f"Find {spec}. Of the first two matches, which has the {'higher recorded voltage' if k=='voltage' else 'tighter tolerance'}? Compare both.",
            [search,compare],f"{ids[values.index(v)]} has {v:g} {units}. The two recorded values in order are {values[0]:g} and {values[1]:g} {units}.",
            proof=dict(field=k,candidates=ids,values=values))
        break


def parts(e,meta,c):
    cid=c["id"]
    label=c.get("short_code") or cid
    obj,lookup=component(e,label)
    if not obj or obj["id"]!=cid:
        label=cid
        obj,lookup=component(e,cid)
    sub="component_intelligence"
    def new(task,prompt,steps,answer,subset=sub):
        return conversation(meta,subset,task,prompt,steps,answer)
    yield new("resolve_code",f"Resolve OOMP identifier {label} to its catalogue name and canonical ID.",
              [lookup],f"{c.get('name',cid)} — {cid}.","mcp_discovery")
    for field,alias in (("part_number_lcsc","LCSC"),("part_number_manufacturer","manufacturer")):
        code=c.get(field)
        if not code or not isinstance(code,str) or len(code)>120 or code==label:
            continue
        found,obs=component(e,code)
        if found and found["id"]==cid:
            yield new("identify_"+alias.lower(),f"Which OOMP record corresponds to {alias} part number {code}?",
                      [obs],cid,"mcp_discovery")
        elif not found and obs[2]["status"]=="ambiguous":
            yield new("ambiguous_"+alias.lower(),f"Can I resolve {code} uniquely?",[obs],
                f"The catalogue reports {obs[2]['total']} candidates. Please confirm the exact package or canonical ID.","mcp_discovery")
    q=dict(identifier=cid)
    pin=e.get(PART,"get_pinout",**q)
    pins=pin.get("pins") or []
    if pins:
        for p in (pins[:1] if len(pins)<3 else (pins[0],pins[len(pins)//2],pins[-1])):
            num=str(p.get("number") or "")
            if not num or not p.get("name") or sum(str(x.get("number"))==num for x in pins)!=1:
                continue
            call=step(PART,"get_pinout",q,dict(id=cid,has_pin_data=True,pins=[p]))
            yield new("part_pin",f"Look up {label}. What is the recorded name of catalogue pin {num}?",
                      [lookup,call],f"Pin {num} is labelled {p['name']}.")
    elif pin.get("has_pin_data") is False:
        yield new("pin_unknown",f"Find the pin assignment of {label}.",
            [lookup,step(PART,"get_pinout",q,pick(pin,"status","id","has_pin_data","pins"))],
            "The catalogue has no pin data for that part. Check the manufacturer pin table before wiring it.")
    assets=e.get(PART,"get_kicad_assets",**q)
    refs=assets.get("references") or {}
    view=step(PART,"get_kicad_assets",q,{**pick(assets,"status","manifest_status","id","references"),
        "assets":[pick(a,"exists","kind","source") for a in assets.get("assets",[])]})
    for field in ("machine_solder","hand_solder","symbol"):
        ref=refs.get(field)
        if not ref and field!="symbol":
            continue
        yield new("asset_"+field,f"Which {field.replace('_',' ')} library reference does OOMP declare for {label}?",
                  [lookup,view],f"{ref}. Check availability in the active library." if ref else
                  "No symbol reference is declared. Resolve the missing library mapping before placement.")
    verify_args=dict(q,variant="machine_solder")
    verification=e.get(PART,"verify_kicad",**verify_args)
    result=pick(verification,"id","status","manifest_status","pins_without_pads","pads_without_pins","manual_review")
    verified=step(PART,"verify_kicad",verify_args,result)
    yield new("verify_assets",f"Check the machine-solder KiCad mapping for {label}. Can I rely on it without review?",
              [lookup,verified],f"The reported status is {result.get('status','unknown')}. "
              "Check the pin functions, pad numbering, orientation and package against manufacturer documentation.")
    evidence=e.get(PART,"list_evidence",**q)
    states={k:pick(v,"status","bytes") for k,v in (evidence.get("files") or {}).items() if isinstance(v,dict)}
    if states:
        available=[k for k,v in states.items() if v.get("status")=="available"]
        yield new("part_evidence",f"Which local drawings or documents are available for {label}?",
            [lookup,step(PART,"list_evidence",q,dict(id=cid,files=states))],
            "Available locally: "+(", ".join(available) or "none")+".","mcp_discovery")
    if refs.get("symbol") and verification.get("status")=="matched":
        yield new("inspect_symbol",f"Resolve {label}, check its symbol mapping and request the symbol definition from the active KiCad library.",
                  [lookup,view],(KI+"__kicad_lib_get_symbol",dict(lib_id=refs["symbol"])),"engineering_workflows")
        if refs.get("machine_solder"):
            yield new("inspect_land_pattern",f"Resolve {label} and verify the machine-solder variant. Retrieve that footprint from KiCad for inspection.",
                [lookup,view,verified],(KI+"__kicad_lib_get_footprint",dict(lib_id=refs["machine_solder"])),"engineering_workflows")
    params=c.get("parameters") or {}
    if any(v in params for v in ("resistance","capacitance")):
        values=", ".join(f"{f} = {params[f]} {unit}" for f,unit in
            (("capacitance","F"),("resistance","ohm"),("voltage","V"),("tolerance","%")) if params.get(f) is not None)
        if values:
            yield new("read_parameters",f"Give the available numerical catalogue specifications for {label} in base electrical units, with tolerance in percent.",
                      [lookup],values+".")
        if params.get("voltage") is None:
            yield new("missing_rating",f"Does {label} have a confirmed voltage rating for my selection?",
                      [lookup],"No voltage rating is shown in this record. Check the exact manufacturer's datasheet before selecting it.")
        yield from parameters(e,meta,c)
