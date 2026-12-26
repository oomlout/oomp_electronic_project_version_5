"""Use the pinned monitor handlers in-process, with real KiPilot stdio on private IPC."""
from contextlib import contextmanager
from pathlib import Path
import re, os, sys, json, shutil, subprocess, hashlib
from unittest.mock import patch

from jsonschema import Draft202012Validator
from boards.practice.session import Session, ROOT, CLI, HIDDEN
from dataset_generator.package import sha
from dataset_generator.protocol import compact
from .plan import LIB, MANIFEST, KIT, SUPPORT

LOCAL = ROOT/"data_not_in_git"
ADAPTER = LOCAL/"practical-adapter/benchmark_tools"
PINS = {"windows_mcp.py":"059e435fa0d161b21aef4501a691538f0b585d551b15451f1571ddc6efc38698",
        "kipilot_session.py":"52060122d7218681f4b39df6015241ebffb88d40a2ec1ca2222fb374cc1bad17",
        "kipilot_guide.md":"c06c92bca8029d73fca66dfff9aca22a4c79c3e125833a1e9299ee6cacbd01c9",
        "oomp_guide.md":"70b98926ba404fca839d8912187c56e611542ee751a352ff913e788e7e40624d"}
if any(sha(ADAPTER/k)!=v for k,v in PINS.items()):
    raise RuntimeError("Monitor adapter has changed. Review the tool contracts before recording.")
sys.path[:0]=[str(ADAPTER.parent),str(LOCAL/"practical-kct")]
from benchmark_tools import windows_mcp as kct, kipilot_session as adapter
from kicad_tools.mcp.server import MCPServer
from importlib.metadata import version

def require(ok,why):
    if not ok:
        raise ValueError(why)


class Pilot(adapter.Pilot):
    def __init__(self, session):
        self.session=session
        self.active=None

    def invoke(self,name,args):
        return self.session.call(name,**args)


def setup(work):
    require(version("kicad-tools")=="0.30.0","Expected kicad-tools 0.30.0")
    require(sha(LIB/"manifest.json")==MANIFEST,"Installed OOMP package differs from kit")
    exe,=(LOCAL/"kipilot-mcp/win64").glob("*/kipilot-mcp.exe")
    require("0.4.0" in str(exe) and CLI==kct.CLI,"Tool version mismatch")
    # Local mirror avoids thousands of SMB reads from every separate KiCad process.
    # Keep the adapter's real full index for lookup. Only stage selected modules.
    kct.footprint_index(kct.LIBRARIES/"footprints")
    kct.oomp_symbols()
    home=work/"environment"
    home.mkdir(exist_ok=True)
    for table in ("sym-lib-table","fp-lib-table"):
        (home/table).write_text(kct.oomp_table(table).replace(LIB.as_posix(),home.as_posix()),encoding="utf8")
    shutil.copyfile(LIB/"OOMP.kicad_sym",home/"OOMP.kicad_sym")
    conf=home/"config/10.99"
    conf.mkdir(exist_ok=True,parents=True)
    for table in ("sym-lib-table","fp-lib-table"):
        shutil.copyfile(home/table,conf/table)
    os.environ.update(KICAD_CONFIG_HOME=str(conf.parent),KICAD_FOOTPRINT_DIR=str(home),
                      KICAD_CLI=str(CLI),KIPILOT_KICAD_TIMEOUT_MS="30000")
    return dict(adapter=PINS,manifest=MANIFEST,kit=sha(KIT/"oomp-sampling.csv"),
                symbols=sha(home/"OOMP.kicad_sym"),kct=version("kicad-tools"),
                kipilot="0.4.0",binary=sha(exe),cli=sha(CLI))


def stage(work,footprint):
    nick,part=footprint.split(":")
    require(nick in ("OOMP_HandSolder","OOMP_MachineSolder") and re.fullmatch(r"[\w.-]+",part),"Unexpected library")
    rel=Path(nick+".pretty")/(part+".kicad_mod")
    dest=work/"environment"/rel
    dest.parent.mkdir(exist_ok=True)
    shutil.copyfile(LIB/rel,dest)
    return sha(dest)


def safe(text):
    if isinstance(text,dict):
        for k,v in text.items():
            safe(k)
            safe(v)
        return text
    if isinstance(text,(list,tuple)):
        for v in text:
            safe(v)
        return text
    if not isinstance(text,str):
        return text
    if re.search(r"(?i)\b[a-z]:[\\/]|\\\\[\w.-]+\\[\w$.-]+\\|/Users/|/home/|<\|im_|<\|vision_|[\w.+-]+@[\w.-]+\.[a-z]{2,}",text):
        raise ValueError("Unsanitized data")
    return text


def clean(x,root):
    if isinstance(x,dict):
        return {k:clean(v,root) for k,v in x.items()}
    if isinstance(x,list):
        return [clean(v,root) for v in x]
    if isinstance(x,str):
        for p in [str(root),root.as_posix()]:
            x=x.replace(p+"\\","").replace(p+"/","").replace(p,".")
        return safe(x.replace("deliverables\\","deliverables/").replace("unit\\","unit/"))
    return x


def brief(name,r):
    if name=="kicad_lib_get_symbol":
        s=r["symbol"]
        return {k:s[k] for k in ("reference","value","unit_count","footprint","pin_count")} | {
            "pins":[[p["number"],p["name"],p["position"]["x_mm"],p["position"]["y_mm"]] for p in s["pins"]]}
    if name=="kicad_sch_get_netlist":
        return dict(count=r["count"],nets=[dict(name=n["name"],sheets=[dict(item_ids=s["item_ids"])
                     for s in n["sheets"]]) for n in r["nets"][:6]])
    if name=="kicad_get_pads":
        return dict(count=r.get("count"),pads=[{k:p[k] for k in ("number","net") if k in p} for p in r["pads"][:12]])
    if name=="kicad_get_footprints":
        return dict(footprints=[{k:v for k,v in p.items() if k in ("reference","lib_id","value","id","pad_count","library_id")}
                                for p in r["footprints"]])
    if name=="check_board":
        return {k:(v if len(v)<960 else v[:500]+"\n[excerpt]\n"+v[-420:]) for k,v in r.items()}
    if name=="kicad_sch_create_items":
        return {k:v for k,v in r.items() if k in ("ok","mutation","dry_run","count","created_count")}
    return r


class Lab:
    def __init__(self,session,case,bank,work):
        self.case,self.bank,self.work=case,bank,work
        self.root=session.root/"sandbox"
        self.folder=self.root/"deliverables/unit"
        (self.root/"boards/unit").mkdir(parents=True)
        self.folder.mkdir(parents=True)
        (self.root/".tools.md").write_text("\n".join((ADAPTER/f).read_text("utf8") for f in
                    ("kipilot_guide.md","oomp_guide.md")),encoding="utf8")
        self.pilot=Pilot(session)
        # Bind exactly the production handlers and schemas, without a second stdio loop.
        with patch.object(MCPServer,"run",lambda server:setattr(self,"tools",server.tools)):
            kct.serve(self.root)
        self.calls=[]
        self.rows=[]
        self.visible=False
        self.version=session.history[0]["result"]["kicad_version"]
        require(self.version.startswith("10.99."),"Expected KiCad 10.99")
        self.sch=self.folder/"board.kicad_sch"
        self.pcb=self.folder/"board.kicad_pcb"

    def call(self,name,**args):
        if name in self.tools:
            spec=self.tools[name]
            schema,description=spec.parameters,spec.description
            key="kct__"+name
        else:
            spec=self.pilot.session.tools[name]
            schema,description=spec["inputSchema"],spec.get("description","")
            key="kipilot__"+name
        tool=dict(type="function",function=dict(name=key,description=description,parameters=schema))
        require(self.bank.setdefault(key,tool)==tool,"Schema drift")
        Draft202012Validator(schema).validate(args)
        if name in self.tools:
            if name in ("assign_footprint","create_pcb_from_schematic","check_board"):
                require(not self.pilot.active,"Close the live document first")
            if name=="create_pcb_from_schematic":
                require(not self.pcb.exists(),"Never overwrite a board")
                shutil.copyfile(self.work/"environment/fp-lib-table",self.folder/"fp-lib-table")
            result=spec.handler(args)
        else:
            result=self.pilot.call(self.root,name,args)
        result=clean(result,self.root)
        require(result.get("ok",True) and not result.get("error"),f"{name}: {str(result)[:300]}")
        if self.visible:
            cid=f"call_{len(self.calls)+1:03d}"
            self.calls.append(dict(id=cid,name=key,arguments=args,result=result))
            self.menu.setdefault(key,None)
            call=dict(id=cid,type="function",function=dict(name=key,arguments=compact(args)))
            self.messages.extend([dict(role="assistant",content="",tool_calls=[call]),
                                  dict(role="tool",tool_call_id=cid,content=compact(brief(name,result)))])
        return result

    def edit(self,name,**args):
        for dry in (True,False):
            result=self.call(name,dry_run=dry,**args)
            require(result.get("dry_run")==dry,"Preview/commit mismatch")
        return result

    def doc(self,action,pcb=False):
        path=self.pcb if pcb else self.sch
        return self.call("kicad_"+action+"_document",path=path.relative_to(self.root).as_posix(),
                         document_type="pcb" if pcb else "schematic",dry_run=False)

    def start(self,prompt,image=None):
        self.visible=True
        self.image=image
        self.menu={}
        self.messages=[dict(role="system",content="Work in deliverables/unit with one active document. Use relative paths. "
             "Tool observations can be excerpts. KiPilot pin tuples are number, name, x and y in sheet mm relative to the origin. "
             "Preview edits, verify saved work and report uncertainty. Never assume a save proves connectivity."),
             dict(role="user",content=("<image>\n" if image else "")+prompt)]

    def finish(self,task,reply):
        self.visible=False
        self.messages.append(dict(role="assistant",content=reply))
        c=self.case
        self.rows.append(dict(id=c["id"]+"-"+str(len(self.rows)),board_id=c["id"],family=c["family"],
            split=c["split"],subset="practical",task=task,difficulty=1 if c["guided"] else 3,
            messages=self.messages,tool_names=list(self.menu),images=[] if not self.image else [dict(bytes=self.image,path=None)],
            validation_json=compact(dict(exercise=c["id"],stage="practical-v3"))))
