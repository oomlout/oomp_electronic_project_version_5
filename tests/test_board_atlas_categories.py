from boards.board_atlas.categories.collect import collect
from boards.board_atlas.categories.working import definitions, allocate
from boards.board_atlas.categories.pages import page


def device(value, *nets):
    return {
        "value": value,
        "pins": [{"pin": str(i), "net": n} for i, n in enumerate(nets, 1)],
    }


def scan(**components):
    return collect(
        {"components": components, "blocks": []},
        {"connectors": {}, "support": {}, "pattern": []},
        "test",
    )


def test_stable_numbers():
    registry = {"interface_digital_i2c": {"def": 7}}
    allocate(registry, {"interface/digital/i2c": ["abc", "def"]})
    allocate(registry, {"interface/digital/i2c": ["xyz"]})
    assert registry == {"interface_digital_i2c": {"def": 7, "abc": 8, "xyz": 9}}


def test_named_socket_and_bus():
    nets = ("GND", "3.3V", "SDI/SDA", "SCK/SCL")
    generic = scan(J1=device("JST_SH4", *nets))
    assert set(generic) == {"interface/digital/i2c"}
    named = scan(J1=device("QWIIC", *nets))
    assert named["connector_standard/i2c/qwiic"][0]["pins"][2] == ["3", "SDI/SDA"]
    assert "connector_standard/i2c/qwiic" not in scan(
        J1=device("QWIIC", "SCL", "SDA", "GND")
    )
    assert not scan(J1=device("QWIIC", "SDA", "GND"), J2=device("JST", "SCL", "VCC"))


def test_differential_pair_needs_device():
    assert not scan(J2=device("Header", "A", "B", "GND"))
    assert "interface/industrial/rs485" in scan(U2=device("RS485", "A", "B", "GND"))
    assert "interface/digital/usb" not in scan(J2=device("USB", "CC1", "GND", "VBUS"))


def test_roles_follow_nets():
    result = scan(
        R1=device("4K7", "SDA", "3V3"),
        R2=device("4K7", "SCL", "GND"),
        R3=device("10k", "RESET", "VCC"),
    )
    assert [
        x["ref"]
        for x in result["component_role/communication/i2c/bus_pull_up_resistor"]
    ] == ["R1"]
    assert result["component_role/programming/reset_bias_resistor"][0]["ref"] == "R3"
    assert result.keys() <= definitions().keys()


def test_preserve_text(tmp_path):
    f = tmp_path / "README.md"
    f.write_text("Human notes\n", encoding="utf8")
    assert page(tmp_path, ["# A"])
    assert page(tmp_path, ["# B"])
    assert not page(tmp_path, ["# B"])
    assert f.read_text(encoding="utf8").startswith("Human notes")


def test_role_sketch_is_independent_of_board():
    from xml.etree import ElementTree
    from boards.board_atlas.categories.roles import role

    tree = definitions()
    drawings = set()
    for path, item in tree.items():
        if path.startswith("component_role/") and not any(
            k.startswith(path + "/") for k in tree
        ):
            svg = role(path, item)
            assert " mm " not in svg
            assert "PCB" not in svg and "reference" not in svg
            ElementTree.fromstring(svg)
            drawings.add(svg)
    assert len(drawings) == 13
