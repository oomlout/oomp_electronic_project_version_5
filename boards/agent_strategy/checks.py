"""Reproducible policy tests and independent KiCad readback on a training fixture."""
import argparse
from collections import Counter
import hashlib
from itertools import product
import json
import os
from pathlib import Path
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from zipfile import ZipFile

from .working import HERE,LOCAL,find_sample,menu
from .guard import Readback,recover,commit_gate,checkpoint
from kicad_agents import sexpr as sx


def check(ok,why):
    if not ok:
        raise AssertionError(why)


def recovery():
    read="kicad_sch_get_symbols"
    write="kicad_sch_place_symbol_from_library"
    tools={read,write}
    counts=Counter()
    # Two possible outcomes, three timing points, multiple identifiers, two
    # reference formats and library identities. They are synthetic permutations.
    for ref,part,applied,lag in product(("J1","U10","D1","C12","RN5","Q7"),("A","B"),(True,False),(0,1,2)):
        counts["trials"]+=1
        counts["blind_retries_would_duplicate"]+=int(applied)
        counts["never_retry_would_miss"]+=int(not applied)
        check(recover("unit",part,1,tools)=="inspect","Read first")
        for _ in range(lag):
            obs=Readback("unit","v1",True,(),pending=True)
            check(recover("unit",part,1,tools,obs)=="blocked","In-flight operation")
            counts["deferred_in_flight"]+=1
        obs=Readback("unit","v2",True,((part,1,True),) if applied else ())
        action=recover("unit",part,1,tools,obs)
        check(action==("preserve" if applied else "preview"),ref)
        counts[action]+=1
        for bad in [Readback("other","v2",True,()),Readback("unit","v2",False,()),
                    Readback("unit","",True,()),Readback("unit","v2",True,((part,1,False),)),
                    Readback("unit","v2",True,((part,1,True),(part,2,True))),
                    Readback("unit","v2",True,((part,1,True),(part,1,True))),
                    Readback("unit","v2",True,(("other",1,True),))]:
            check(recover("unit",part,1,tools,bad)=="blocked","Untrusted state")
            counts["abstentions"]+=1
    check(recover("unit","A",1,{write})=="blocked","No read tool")
    check(recover("unit","A",1,{read},Readback("unit","v1",True,()))=="blocked","No placement tool")
    action=(write,"canonical-arguments")
    proposal=("unit","v1",action,True)
    for flags in product((False,True),repeat=7):
        doc,revision,payload,success,present,permission,confirmed=flags
        now=("unit" if doc else "other","v1" if revision else "v2",action if payload else (write,"changed"),success)
        allowed=commit_gate(proposal,now,write,tools if present else {read},permission,confirmed)
        check(allowed==all(flags),"Stale or unauthorized commit")
        counts["allowed" if allowed else "denied"]+=1
    return dict(counts)


def netlist(path):
    return {net.attrib["name"].lstrip("/"):[p.attrib["ref"]+"."+p.attrib["pin"] for p in net.findall("node")]
            for net in ET.parse(path).findall("./nets/net")}


def verify_fixture(stage):
    with ZipFile(stage/"review/fixtures.zip") as archive:
        key=next(p for p in archive.namelist() if p.startswith("train-") and p.endswith("/receipt.json")
                 and json.loads(archive.read(p))["case"]["goal"]=="open_pin")
        rec=json.loads(archive.read(key))
        case=rec["case"]
        proof=rec["proof"]
        check(case["split"]=="train","Evaluation examples are not tuning data")
        with tempfile.TemporaryDirectory(dir=LOCAL) as temp:
            folder=Path(temp)
            results={}
            for phase in ("before","after"):
                d=folder/phase
                d.mkdir()
                for name,expected in proof[phase].items():
                    if name not in ("board.kicad_sch","board.kicad_pcb","board.kicad_pro"):
                        continue
                    blob=archive.read(case["id"]+"/"+phase+"/"+name)
                    check(hashlib.sha256(blob).hexdigest()==expected,"Unexpected CAD bytes")
                    (d/name).write_bytes(blob)
                subprocess.run([os.getenv("KICAD_CLI",r"C:\Program Files\KiCad\10.99\bin\kicad-cli.exe"),
                    "sch","export","netlist","--format","kicadxml","-o","fresh.xml","board.kicad_sch"],
                    cwd=d,timeout=90,check=True,capture_output=True,creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0),
                    env=dict(os.environ,KICAD_CONFIG_HOME=str(folder/"config")))
                results[phase]=netlist(d/"fresh.xml")
            # Expected groups come from the private intent, never from the model's answer.
            groups=proof["expected"]["groups"]
            def compare(observed):
                connected={n:p for n,p in observed.items() if not n.startswith("unconnected-")}
                isolated=[pins for n,pins in observed.items() if n.startswith("unconnected-")]
                isolated_ok=(all(len(pins)==1 for pins in isolated) and
                       sorted(p[0] for p in isolated)==sorted(proof["expected"]["isolated"]))
                return isolated_ok and checkpoint(True,groups,connected,True,True)=="connectivity_verified"
            check(not compare(results["before"]) and compare(results["after"]),"Open versus repaired")
            board=sx.load(folder/"after/board.kicad_pcb")
            nets={n[1]:n[2].lstrip("/") for n in sx.children(board,"net")}
            expected={pin:net for net,pins in results["after"].items() for pin in pins}
            pads={}
            for component in sx.children(board,"footprint"):
                fields={p[1]:p[2] for p in sx.children(component,"property")}
                ref=fields["Reference"]
                check(component[1]==proof["expected"]["parts"][ref]["fp"],"Footprint mismatch")
                for pad in sx.children(component,"pad"):
                    if not pad[1]:
                        continue
                    net=sx.values(pad,"net")
                    name=nets.get(net[0],net[-1]).lstrip("/")
                    pin=ref+"."+pad[1]
                    check(expected.get(pin)==name,"Net mismatch")
                    pads[pin]=name
            check(pads==expected,"Missing pad")
            matched=results["after"]
            faults=Counter()
            for n,pins in list(matched.items()):
                for pin in pins:
                    for other in [k for k in matched if k!=n]+[None]:
                        bad={k:list(v) for k,v in matched.items()}
                        bad[n].remove(pin)
                        if other:
                            bad[other].append(pin)
                        check(not compare(bad),"Injected connectivity fault escaped")
                        faults["wrong_net" if other else "missing_pin"]+=1
            return dict(exercise=case["id"],before_pass=False,after_pass=True,
                        labels_before=sorted(n for n in results["before"] if not n.startswith("unconnected-")),
                        labels_after=sorted(n for n in results["after"] if not n.startswith("unconnected-")),
                        pins=len(expected),injected_faults_rejected=dict(faults))


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--pilot",type=Path,default=LOCAL/"pilot-test-3wz4vlls/output")
    ap.add_argument("--out",type=Path,default=HERE/"results")
    args=ap.parse_args()
    result=dict(simulation=recovery())
    print(result,flush=True)
    result["saved_cad"]=verify_fixture(args.pilot)
    print(result["saved_cad"],flush=True)
    args.out.mkdir(exist_ok=True,parents=True)
    (args.out/"checks.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf8")


if __name__=="__main__":
    main()
