from types import SimpleNamespace

import pytest
import yaml

from .working import read_component, write_components
from kicad_agents.workbook_stages import WorkbookStages


def part(ref, value="10k", net="GND"):
    return dict(reference=ref, schematic={"units": [{"library_id": "Device:R",
                "properties": {"Value": value}, "pins": [{"net": net}]}]},
                pcb=dict(reference=ref, uuid="pad-" + ref, value=value, library_id="R_0603",
                         position={"x": int(ref[1:])}, pads=[{"number": "1", "net": net}],
                         size={"pads_local": {"width": 1.6}, "pads_placed": {"x": int(ref[1:])}}),
                oomp=dict(status="matched", accepted=True, oomp_id="resistor", reasons=[ref]))


def test_local_inheritance_and_manifest(tmp_path):
    source = tmp_path / "working.yaml"
    raw = b"# preserved\r\nid: resistor\r\n"
    source.write_bytes(raw)
    index = SimpleNamespace(by_id={"resistor": {"working_yaml": source}})
    components = [part("R10", net="POWER"), part("R2"), part("R3", "47k"), part("R4"), part("R5")]
    components[-2]["oomp"]["status"] = "candidate"
    components[-1]["oomp"]["status"] = "not_applicable"
    out = tmp_path / "data/generated_data"
    write_components(out, components, index)
    folder = out / "components"
    files = set(folder.iterdir())
    assert {p.name for p in files} == {"R2.yaml", "R3.yaml", "R4.yaml", "R10.yaml"}
    assert files <= set(WorkbookStages(tmp_path / "cache").outputs("match", tmp_path))
    assert yaml.safe_load((folder / "R10.yaml").read_bytes())["inherits"] == "R2.yaml"
    for component in components[:-1]:
        p = out / component["generated_file"]
        restored = read_component(p)
        assert restored.pop("oomp_working_yaml").encode() == raw
        assert restored == component
        if p.name != "R10.yaml":
            assert "inherits" not in yaml.safe_load(p.read_bytes())
    dates = {p: p.stat().st_mtime_ns for p in files}
    write_components(out, list(reversed(components)), index)
    assert dates == {p: p.stat().st_mtime_ns for p in files}
    (folder / "R2.yaml").write_text("manual: true")
    with pytest.raises(ValueError, match="Changed component parent"):
        read_component(folder / "R10.yaml")
    with pytest.raises(ValueError, match="Preserving"):
        write_components(out, components, index)
    assert source.read_bytes() == raw


def test_filename_safety_and_stale_records(tmp_path):
    index = SimpleNamespace(by_id={})
    parts = [part("R1") for _ in range(4)]
    for c, name in zip(parts, ["a/b", "A_B", "CON", "../bad"]):
        c["reference"] = name
    write_components(tmp_path, parts, index)
    folder = tmp_path / "components"
    assert len({p.name.lower() for p in folder.iterdir()}) == 4
    manual = folder / "mine.yaml"
    manual.write_text("inherits: ../bad.yaml")
    with pytest.raises(ValueError, match="Invalid component filename"):
        read_component(manual)
    write_components(tmp_path, [], index)
    assert list(folder.iterdir()) == [manual]
