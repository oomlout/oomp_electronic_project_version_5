"""Check explicitly reviewed, differently named Eagle board and schematic pairs."""
from collections import defaultdict
from hashlib import sha256
from pathlib import Path, PurePosixPath
from tempfile import TemporaryDirectory
import shutil
import subprocess
from xml.etree import ElementTree
from urllib.parse import quote
from urllib.request import urlopen
import re


def via_array(xml):
    """Limit the board-only exception to independently drilled prototyping pads."""
    board = ElementTree.fromstring(xml).find("./drawing/board")
    if board is None or board.findall(".//pad") or board.findall(".//smd"):
        raise ValueError("Expected an Eagle board without component pads")
    signals = board.findall("./signals/signal")
    positions = set()
    for signal in signals:
        if len(signal)!=1 or signal[0].tag!="via" or signal[0].get("extent")!="1-16":
            raise ValueError("Expected one isolated through via per signal")
        via = signal[0]
        positions.add((float(via.attrib["x"]),float(via.attrib["y"])))
    if not signals or len(positions)!=len(signals):
        raise ValueError("Missing or overlapping prototyping vias")
    return dict(vias=len(positions),sha256=sha256(xml).hexdigest())


def import_array(cli, original, converted, evidence):
    from kicad_agents.work_queue import progress
    with TemporaryDirectory(prefix="oomp-array-") as tmp:
        source = Path(tmp)/"working.brd"
        shutil.copy2(original/source.name, source)
        if via_array(source.read_bytes())!=evidence:
            raise ValueError("Eagle via array changed before conversion")
        pcb = source.with_suffix(".kicad_pcb")
        command = [str(cli),"pcb","import","--format","eagle","-o",pcb.name,source.name]
        progress(subprocess.list2cmdline(command),indent=8)
        result = subprocess.run(command,cwd=tmp,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT,text=True,encoding="utf-8",errors="replace",
                                creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0),timeout=180)
        for line in result.stdout.splitlines():
            progress(line,indent=8)
        result.check_returncode()
        text = pcb.read_text(encoding="utf-8")
        if not text.startswith("(kicad_pcb") or len(re.findall(r"(?m)^\s*\(via\s",text))!=evidence["vias"]:
            raise ValueError("Converted via count differs from the reviewed board")
        shutil.copy2(pcb,converted/pcb.name)


def review_array(inspection, candidate):
    repo, commit, path = inspection["repository"], inspection["commit"], candidate["path"]
    if (candidate.get("source_format")!="eagle" or candidate.get("has_schematic")
            or inspection.get("eagle_schematics")!=[] or candidate.get("project_file_extensions")!=[".brd"]
            or candidate.get("eagle_board_storage")!="xml" or ".." in PurePosixPath(path).parts
            or not re.fullmatch(r"[\w.-]+/[\w.-]+",repo) or ".." in repo.split("/")
            or not re.fullmatch("[0-9a-f]{40}",commit)):
        raise ValueError("Expected an inspected XML board with no Eagle schematics in the repository")
    with urlopen(f"https://raw.githubusercontent.com/{repo}/{commit}/{quote(path)}",timeout=45) as stream:
        return via_array(stream.read())


def review(inspection, candidate, schematic):
    relative_schematic(schematic)
    repo = inspection["repository"]
    commit = inspection["commit"]
    if (candidate.get("source_format")!="eagle" or candidate.get("has_schematic")
            or schematic not in inspection.get("eagle_schematics",[])
            or not re.fullmatch(r"[\w.-]+/[\w.-]+",repo) or ".." in repo.split("/")
            or not re.fullmatch("[0-9a-f]{40}",commit)):
        raise ValueError("Expected an unmatched Eagle board and an inspected schematic")
    def fetch(name):
        with urlopen(f"https://raw.githubusercontent.com/{repo}/{commit}/{quote(name)}",timeout=45) as stream:
            return stream.read()
    stats = check_pair(fetch(candidate["path"]),fetch(schematic))
    note = (f"Reviewed {schematic} at {commit}. Matched {stats['packages']} packages, "
            f"{stats['nets']} signals and {stats['contacts']} explicit pad connections to the PCB.")
    if stats.get("artwork"):
        note += " Board-only graphics without pads or holes: " + ", ".join(stats["artwork"]) + "."
    if stats.get("shell"):
        note += (" Additional PCB ground pads map to unplaced, request-only shell power pins: "
                 + ", ".join(stats["shell"]) + ". These connections are not drawn on the sheet.")
    return note


def relative_schematic(path):
    if (not isinstance(path,str) or not path.lower().endswith(".sch")
            or ":" in path or "\\" in path or PurePosixPath(path).is_absolute()
            or ".." in PurePosixPath(path).parts or PurePosixPath(path).as_posix()!=path):
        raise ValueError("Expected an in-repository Eagle schematic path")
    return path


def check_pair(board_xml, schematic_xml):
    board = ElementTree.fromstring(board_xml).find("./drawing/board")
    schematic = ElementTree.fromstring(schematic_xml).find("./drawing/schematic")
    if board is None or schematic is None:
        raise ValueError("Expected Eagle XML board and schematic")
    elements = {e.get("name"):e for e in board.findall("./elements/element")}
    packages = {key:e.get("package") for key,e in elements.items()}
    footprints = {(lib.get("name"),p.get("name")):p for lib in board.findall("./libraries/library")
                  for p in lib.findall("./packages/package")}
    instances = {(i.get("part"),i.get("gate")) for i in schematic.findall("./sheets/sheet/instances/instance")}
    libraries = {lib.get("name"):lib for lib in schematic.findall("./libraries/library")}
    pins, devices, shell = {}, {}, set()
    for part in schematic.findall("./parts/part"):
        name = part.get("name")
        lib = libraries[part.get("library")]
        variants = [(ds,d) for ds in lib.findall("./devicesets/deviceset")
                    if ds.get("name")==part.get("deviceset")
                    for d in ds.findall("./devices/device") if d.get("name")==part.get("device")]
        if len(variants)!=1:
            raise ValueError(f"Ambiguous schematic device for {name}")
        device_set,device = variants[0]
        if not device.get("package"):
            continue  # Supply symbols and drawing frames have no PCB pads.
        devices[name] = device.get("package")
        shell_symbols = {gate.get("symbol") for gate in device_set.findall("./gates/gate")
                         if gate.get("name")=="SHELL" and gate.get("addlevel")=="request"}
        power_pins = {pin.get("name") for sym in lib.findall("./symbols/symbol")
                      if sym.get("name") in shell_symbols for pin in sym.findall("pin")
                      if pin.get("direction")=="pwr" and re.fullmatch(r"GND@\d+",pin.get("name",""))}
        for connection in device.findall("./connects/connect"):
            pins[name,connection.get("gate"),connection.get("pin")] = connection.get("pad").split()
            if (connection.get("gate")=="SHELL" and (name,"SHELL") not in instances
                    and connection.get("pin") in power_pins):
                shell.update((name,pad) for pad in connection.get("pad").split())
    artwork = []
    for key in sorted(packages.keys()-devices.keys()):
        e = elements[key]
        footprint = footprints.get((e.get("library"),e.get("package")))
        if (not e.get("value") and footprint is not None and len(footprint)
                and all(t.tag in {"description","text","circle","rectangle","wire","polygon"} for t in footprint)):
            artwork.append(key)
            del packages[key]
    if not packages or packages!=devices:
        raise ValueError("Schematic references or packages differ from the PCB")
    nets = defaultdict(set)
    for net in schematic.findall("./sheets/sheet/nets/net"):
        for pin in net.findall(".//pinref"):
            name = pin.get("part")
            if name in devices:
                for pad in pins[name,pin.get("gate"),pin.get("pin")]:
                    nets[net.get("name")].add((name,pad))
    signals = {signal.get("name"):{(c.get("element"),c.get("pad")) for c in signal.findall("contactref")}
               for signal in board.findall("./signals/signal") if signal.findall("contactref")}
    extra = signals.get("GND",set()) - nets.get("GND",set())
    if extra and extra==shell and all(any(ref==name for ref,_ in nets.get("GND",set())) for name,_ in extra):
        signals["GND"] -= extra
    if not signals or signals!=nets:
        raise ValueError("Eagle signal names or connected pads differ")
    stats = dict(packages=len(packages),nets=len(signals),contacts=sum(map(len,signals.values())))
    if artwork:
        stats["artwork"] = artwork
    if extra:
        stats["shell"] = [f"{ref}.{pad}" for ref,pad in sorted(extra)]
    return stats
