from boards.board_atlas.evidence import candidates, concordance
from boards.board_atlas.files import CONFIG, check_sources, digest, load, publish
from boards.board_atlas.survey import blocks, interfaces


def test_deliberate_interfaces():
    assert interfaces({"SDA", "SCK", "USB_D+", "SWCLK"}) == {}
    assert interfaces({"SDA", "SCL", "N$1"}) == {"I2C": ["SCL", "SDA"]}
    assert interfaces({"MOSI", "SCLK"}) == {"SPI": ["MOSI", "SCLK"]}


def test_optional_blocks():
    assert not list(blocks({}))
    assert list(blocks({"blocks": [{"part_id": "a"}, {"part_id": "b"}],
                        "components": [{"part_id": "unrelated"}]})) == ["a", "b"]


def test_pad_number_and_net_must_agree():
    symbols = [{"reference": ref, "pins": [{"pin": "1", "net": "VDD"}, {"pin": "2", "net": "GND"}]}
               for ref in ("C1", "U1")]
    features = {n: [dict(kind="pad", reference=r, number=str(i), net=n) for r in ("C1", "U1")]
                for i, n in enumerate(("VDD", "GND"), 1)}
    assert candidates(symbols, concordance(symbols, features)[1]) == [("C1", "VDD", "U1")]
    features["GND"][0]["number"] = "02"
    assert not candidates(symbols, concordance(symbols, features)[1])
    features["GND"][0].update(number="2", net="AGND")
    assert not candidates(symbols, concordance(symbols, features)[1])


def test_source_and_incremental_publish(tmp_path):
    name = tmp_path/"example"
    assert publish(name, "data")
    first = name.stat().st_mtime_ns
    assert not publish(name, "data")
    assert name.stat().st_mtime_ns == first
    manifest = tmp_path/"manifest"
    record = {"files": [{"path": "example", "sha256": digest(b"data")}]}
    assert check_sources(manifest, record)
    assert publish(name, "different")
    assert not check_sources(manifest, record)
    assert not check_sources(manifest, {})


def test_pilot_scope():
    assert len(set(load(CONFIG/"pilot.yaml"))) == 5
