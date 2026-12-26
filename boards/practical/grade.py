"""Independent saved-artifact checks. KiPilot netlist item IDs are never treated as pin numbers."""
from collections import Counter
from pathlib import Path
import subprocess, xml.etree.ElementTree as ET
from kicad_agents import sexpr as sx
from .lab import CLI,HIDDEN,require,safe,sha


def export(folder,kind,*extra):
    name="sheet.pdf" if kind=="pdf" else "pins.xml"
    subprocess.run([CLI,"sch","export",kind,*extra,"-o",name,"board.kicad_sch"],cwd=folder,
                   check=True,capture_output=True,timeout=55,creationflags=HIDDEN)
    return folder/name


def preview(folder,x,y):
    import pymupdf
    from dataset_generator.views import crop
    with pymupdf.open(export(folder,"pdf")) as pdf:
        return crop(pdf,dict(page=1,at_mm=[x,y]))


def prop(node,key):
    return next(p[2] for p in sx.children(node,"property") if p[1]==key)


def symbols(path):
    result={}
    for n in sx.children(sx.load(path),"symbol"):
        ref=prop(n,"Reference")
        require(ref not in result,"Ambiguous reference "+ref)
        result[ref]=dict(uid=sx.value(n,"uuid"),lib=sx.value(n,"lib_id"),unit=sx.value(n,"unit"),
                         at=list(map(float,sx.values(n,"at"))),mirror=sx.value(n,"mirror"),
                         value=prop(n,"Value"),fp=prop(n,"Footprint"))
    return result


def observe(folder):
    xml=ET.parse(export(folder,"netlist","--format","kicadxml"))
    groups={}
    for n in xml.findall("./nets/net"):
        name=n.get("name").lstrip("/")
        pins=sorted(p.get("ref")+"."+p.get("pin") for p in n.findall("node"))
        require(name not in groups,"Duplicate exported net")
        groups[name]=pins
    return groups


def verify_sch(folder,expected):
    path=folder/"board.kicad_sch"
    actual=symbols(path)
    require(set(actual)==set(expected["parts"]),"Wrong or missing saved symbol")
    for ref,fields in expected["parts"].items():
        for k,v in fields.items():
            require(actual[ref][k]==v,f"Unexpected {ref} {k} {actual[ref][k]} vs {v}")
    groups=observe(folder)
    remaining=groups.copy()
    for name,pins in expected["groups"].items():
        require(remaining.pop(name,None)==sorted(pins),f"Wrong saved group {name}: {str(groups)[:270]}")
    require(all(len(p)==1 and n.startswith("unconnected-") for n,p in remaining.items()),
            "Unexpected net or short")
    require(sorted(p[0] for p in remaining.values())==sorted(expected["isolated"]),"Missing or joined isolated pin")
    points=[list(map(float,sx.values(n,"at")[:2])) for n in sx.children(sx.load(path),"no_connect")]
    require(sorted(points)==sorted(expected["nc"]),"No-connect markers differ")
    return groups


def verify_pcb(path,parts,groups,pad_counts):
    expected={pin:n for n,pins in groups.items() for pin in pins}
    seen=set()
    board=sx.load(path)
    nets={n[1]:n[-1].lstrip("/") for n in sx.children(board,"net")}
    for fp in sx.children(board,"footprint"):
        ref=prop(fp,"Reference")
        require(ref in parts and ref not in seen and fp[1]==parts[ref]["fp"],"Wrong PCB identity "+ref)
        seen.add(ref)
        pads=sx.children(fp,"pad")
        require(dict(Counter(p[1] for p in pads))==pad_counts[ref],"Pad multiplicity changed "+ref)
        for pad in pads:
            pin=ref+"."+pad[1]
            net=sx.values(pad,"net")
            name=(nets.get(net[0],net[-1]) if net else "").lstrip("/")
            require((not pad[1] and not name) or (pin in expected and expected[pin]==name),
                    "Wrong saved pad net "+pin+" "+name)
    require(seen==set(parts),"Missing PCB references")


def save_files(folder,out):
    out.mkdir(exist_ok=True)
    hashes={}
    for p in folder.iterdir():
        if p.suffix in (".kicad_sch",".kicad_pcb",".kicad_pro",".rpt"):
            safe(p.read_text("utf8"))
            (out/p.name).write_bytes(p.read_bytes())
            hashes[p.name]=sha(p)
    return hashes
