"""Produce isolated, unpowered contact sheets and native XML source netlists on CPU."""
from collections import Counter
from pathlib import Path
import hashlib,json,os,re,subprocess,uuid
from xml.etree import ElementTree as ET
from kicad_agents import sexpr as sx
from boards.practical.plan import candidates,plan,SUPPORT,LIB,MANIFEST

ROOT=Path(__file__).resolve().parents[2]
WORK=ROOT/"data_not_in_git/agent-v4"
PARENT=Path("E:/retired-oomp-20261223")
OUT=Path("E:/kicad_with_oomp")
CLI=Path(r"C:\Program Files\KiCad\10.99\bin\kicad-cli.exe")
PIN="4fc1833f5b3e512fe6bd722ad078c5c94a7957755001b16a046a24171882cb12"
def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()

def write(p,obj):
    p.parent.mkdir(exist_ok=True,parents=True)
    tmp=p.with_suffix(".writing")
    tmp.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+"\n",encoding="utf8")
    tmp.replace(p)

def read(p):
    return json.loads(p.read_bytes())

def quoted(v):
    return json.dumps(v,ensure_ascii=False)

def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()

def uid(text):
    return str(uuid.uuid5(uuid.NAMESPACE_URL,"oomp-kicad-v4/"+text))

def symbol(line):
    node=sx.loads(line)
    meta={p[1]:p[2] for p in sx.children(node,"property")}
    pins=[]
    for section in sx.children(node,"symbol"):
        unit,style=map(int,section[1].rsplit("_",2)[-2:])
        if unit>1 or style>1:
            raise ValueError("alternate body or multiple units")
        for p in sx.children(section,"pin"):
            pins.append(dict(n=sx.value(p,"number"),name=sx.value(p,"name"),at=list(map(float,sx.values(p,"at"))),type=p[1]))
    if len({p["n"] for p in pins})!=len(pins) or len({tuple(p["at"][:2]) for p in pins})!=len(pins):
        raise ValueError("stacked or shared pins")
    return meta,pins

def make(c,row,lines,aux,slot,rootid,idx):
    name=c["part"]
    meta,pins=symbol(lines[name])
    if len(pins)!=c["pins"]:
        raise ValueError("pin count differs")
    valid=[p for p in pins if p["type"]!="no_connect" and not re.fullmatch(
        r"(?:D?NC|NO_CONNECT|RESERVED)\d*",p["name"].upper().replace(".","")) and re.fullmatch("[A-Za-z0-9]+",p["n"])]
    if not valid:
        raise ValueError("no usable contact")
    chosen=valid[c["contact"]%len(valid)]
    fp=row[c["variant"]+"_footprint"]
    nickname,ident=fp.split(":")
    if ident!=name or nickname not in ("OOMP_HandSolder","OOMP_MachineSolder"):
        raise ValueError("footprint mapping")
    file=LIB/(nickname+".pretty")/(ident+".kicad_mod")
    pads=sx.children(sx.load(file),"pad")
    if {p[1] for p in pads if p[1]}!={p["n"] for p in pins}:
        raise ValueError("pad numbering")
    ref=meta["Reference"].rstrip("?")+str(idx)
    if not re.fullmatch("[a-zA-Z]+[0-9]+",ref):
        raise ValueError("reference")
    x=round(c["x"]+(slot%4)*165.1,3)
    y=round(c["y"]+(slot//4)*127,3)
    base=c["id"]
    angle=180 if idx%3==0 else 0
    sign=-1 if angle else 1
    def pos(p):
        return [round(x+sign*p["at"][0],4),round(y-sign*p["at"][1],4)]
    point=pos(chosen)
    dx,dy={0:(-1,0),90:(0,1),180:(1,0),270:(0,-1)}[(int(chosen["at"][2])+angle)%360]
    end=[round(point[0]+dx*2.54,4),round(point[1]+dy*2.54,4)]
    def instance(key,ref,x,y,rot,value,foot,pins):
        fields="".join(f'(property "{k}" {quoted(v)} (at {x} {y} 0) (effects (font (size 1.27 1.27)) (hide yes)))'
                       for k,v in (("Reference",ref),("Value",value),("Footprint",foot)))
        pids="".join(f'(pin {quoted(p["n"])} (uuid "{uid(base+ref+p["n"])}"))' for p in pins)
        return f'(symbol (lib_id "OOMP:{key}") (at {x} {y} {rot}) (unit 1) (in_bom yes) (on_board yes) (uuid "{uid(base+ref)}") {fields} {pids} (instances (project "contacts" (path "/{rootid}" (reference "{ref}") (unit 1)))))'
    parts=[instance(name,ref,x,y,angle,meta["Value"],fp,pins)]
    for p in pins:
        if p!=chosen:
            u,v=pos(p)
            parts.append(f'(no_connect (at {u} {v}) (uuid "{uid(base+"nc"+p["n"])}"))')
    net=f"CONTACT_{idx}"
    primary=ref+"."+chosen["n"]
    need={net:[primary]}
    def wire(label,p,q,unique):
        parts.append(f'(wire (pts (xy {p[0]} {p[1]}) (xy {q[0]} {q[1]})) (stroke (width 0) (type default)) (uuid "{uid(base+"w"+unique)}"))')
        parts.append(f'(label "{label}" (at {q[0]} {q[1]} 0) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid "{uid(base+"l"+unique)}"))')
    wire(net,point,end,"target")
    tap=f"PROBE_{idx}"
    labels=[[net,tap]]
    if c["split"]=="validation":
        labels.append([tap,f"OUT_{idx}"])
    elif c["split"]=="test":
        labels.append([net,f"SECOND_{idx}"])
    elif idx%2==0:
        labels.append([net,tap])
    for j,pair in enumerate(labels):
        r="R"+str(10000+2*idx+j)
        rx=round(x+45.72+j*22.86,3)
        parts.append(instance(SUPPORT,r,rx,y,0,aux[0]["Value"],aux[0]["Footprint"],aux[1]))
        for pin,label in zip(aux[1],pair,strict=True):
            at=[round(rx+pin["at"][0],4),round(y-pin["at"][1],4)]
            wire(label,at,[round(at[0]+5.08,4),at[1]],r+"."+pin["n"])
            need.setdefault(label,[]).append(r+"."+pin["n"])
    return "".join(parts),dict(**c,ref=ref,value=meta["Value"],origin=[x,y],angle=angle,pin=chosen,point=point,
        end=end,groups=need,isolated=[ref+"."+p["n"] for p in pins if p!=chosen],net=net,
        symbol=row["symbol"],footprint=fp,pads=len(pads),numbered=sorted(set(p[1] for p in pads if p[1])),
        pad_sha=sha(file),symbol_sha=digest(lines[name]))

def create(limit=None):
    if sha(PARENT/"sft/SHA256SUMS")!=PIN or sha(LIB/"manifest.json")!=MANIFEST:
        raise ValueError("Different joint release or OOMP manifest")
    inherited={r["board_id"]:r["split"] for r in map(json.loads,(PARENT/"sft/provenance/parts.jsonl").read_text("utf8").splitlines())}
    rows=candidates()
    lines={line.split('"')[1]:line.strip() for line in (LIB/"OOMP.kicad_sym").read_text("utf8").splitlines() if line.startswith('  (symbol "')}
    aux=symbol(lines[SUPPORT])
    work=WORK/"contacts"
    work.mkdir(parents=True,exist_ok=True)
    cases=list(plan(rows,inherited))
    keep=[]
    rejected=[]
    for split in ("train","validation","test"):
        selected=[c for c in cases if c["split"]==split]
        if limit:
            selected=selected[:limit if split=="train" else limit//10]
        for first in range(0,len(selected),20):
            key=f"{split}-{first:04}"
            if not limit and split!="train" and first==40:
                key+="-extended"
            folder=work/key
            folder.mkdir(exist_ok=True)
            if (folder/"source.json").exists():
                saved=read(folder/"source.json")
                keep.extend(saved["accepted"])
                rejected.extend(saved["excluded"])
                continue
            accepted=[]
            excluded=[]
            rootid=uid(key+"/contacts")
            lib={SUPPORT}
            items=[]
            candidates_for_sheet=[]
            for slot,c in enumerate(selected[first:first+20]):
                try:
                    item,info=make(c,rows[c["part"]],lines,aux,slot,rootid,first+slot+1)
                except (ValueError,KeyError,FileNotFoundError) as err:
                    excluded.append([c["id"],str(err)[:160]])
                    continue
                lib.add(c["part"])
                items.append(item)
                candidates_for_sheet.append(info)
            if items:
                symbols="\n".join(lines[n].replace('(symbol "'+n+'"','(symbol "OOMP:'+n+'"',1) for n in sorted(lib))
                sch=folder/"contacts.kicad_sch"
                sch.write_text(f'(kicad_sch (version 20261130) (generator "oomp") (uuid "{rootid}") (paper "A0") (lib_symbols {symbols})\n'+"\n".join(items)+'\n(sheet_instances (path "/" (page "1"))))\n',encoding="utf8")
                netfile=folder/"contacts.xml"
                result=subprocess.run([CLI,"sch","export","netlist","--format","kicadxml","-o",netfile.name,sch.name],
                            cwd=folder,env=dict(os.environ,KICAD_CONFIG_HOME=str(work/"config")),timeout=120,
                            capture_output=True,creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
                if result.returncode:
                    raise RuntimeError(result.stderr.decode("utf8","replace")[:500])
                nets={n.get("name").lstrip("/"):sorted(p.get("ref")+"."+p.get("pin") for p in n.findall("node"))
                      for n in ET.parse(netfile).findall("./nets/net")}
                isolated={v[0] for n,v in nets.items() if n.startswith("unconnected-") and len(v)==1}
                sh=sha(sch)
                for info in candidates_for_sheet:
                    if all(nets.get(n)==sorted(pins) for n,pins in info["groups"].items()) and set(info["isolated"])<=isolated:
                        accepted.append(dict(info,source=key,source_sha=sh))
                    else:
                        excluded.append([info["id"],"unresolved exported membership"])
            write(folder/"source.json",dict(accepted=accepted,excluded=excluded))
            keep.extend(accepted)
            rejected.extend(excluded)
            print(key,len(keep),"grounded cases",len(rejected),"exclusions",flush=True)
    write(WORK/("pilot_contacts.json" if limit else "full_contacts.json"),dict(accepted=keep,excluded=rejected))

if __name__=="__main__":
    import sys
    create(500 if "--pilot" in sys.argv else None)
