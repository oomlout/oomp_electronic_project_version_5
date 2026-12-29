"""Read-only catalogue study. Writes new illustrations and reports only."""

from pathlib import Path
import csv, json, collections
from .membership import examples
from project_config import COMPONENT_PARTS
import yaml


def taxonomy(identifier):
    if not identifier:
        return []
    source = COMPONENT_PARTS / identifier / "web.yaml"
    path = yaml.safe_load(source.read_text(encoding="utf8"))["taxonomy"]["path"]
    assert "_".join(path) == identifier
    return path


from project_config import PAGES_URL, PROJECT_URL

if __name__ == "__main__":
    D = Path("report/functional_blocks/harvest/catalogue")
    boards = {
        r["short"]: r
        for r in csv.DictReader((D / "reconciliation/boards.csv").open(encoding="utf8"))
    }

    def get(k):
        p = (
            Path("parts")
            / boards[k]["project_id"]
            / "oomp_normalized/analysis/functional_blocks.yaml"
        )
        if boards[k]["wave"] == "pilot":
            from boards.functional_blocks.common.working import read

            return read(p)
        return json.loads(p.read_bytes())

    hits = json.loads((D / "search.json").read_bytes()) + json.loads(
        (D.parent.parent / "block_search.json").read_bytes()
    )
    by = collections.defaultdict(list)
    for h in hits:
        by[h["board"]].append(h)
    vendors = {
        "adafruit",
        "sparkfun",
        "sparkfun_x",
        "hanqaqa",
        "jedp",
        "electrolama",
        "dangerousprototypes",
        "soldered_electronics",
    }

    def clean(a):
        return "/".join(a[1:-1] if a[-1] in vendors else a[1:])

    out = Path("report/functional_blocks/proposals/patterns")
    out.mkdir(parents=True, exist_ok=True)

    def save(name, data):
        (out / name).write_text(data, encoding="utf8")

    def link(k, b=""):
        return (
            PAGES_URL
            + "/parts/"
            + boards[k]["project_id"]
            + "/functional_blocks.html"
            + ("#" + b if b else "")
        )

    one, ring, mcu = "9cb623", "178a0c", "5fe10d"
    docs = {k: get(k) for k in (one, ring, mcu)}
    names = {one: "WS2812B breakout", ring: "NeoPixel Ring 12", mcu: "CH552 QT Py"}

    def net(k, r, p):
        return next(x["net"] for x in docs[k]["components"][r]["pins"] if x["pin"] == p)

    assert net(one, "JP1", "2") == net(one, "U1", "4") == "DI"
    assert net(one, "U1", "2") == net(one, "JP2", "2") == "DO"
    assert net(mcu, "IC1", "8") == net(mcu, "LED1", "1") == "NEOPIX"
    assert net(mcu, "LED1", "3").startswith("unconnected-")
    for i in range(1, 12):
        assert net(ring, "LED" + str(i), "DO") == net(ring, "LED" + str(i + 1), "DI")
    assert net(ring, "JP1", "1") == net(ring, "LED1", "DI") and net(
        ring, "JP2", "1"
    ) == net(ring, "LED12", "DO")
    import io

    def table(file, rows):
        buf = io.StringIO(newline="")
        w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
        save(file, buf.getvalue())

    patterns = json.loads((D / "parts.json").read_bytes())
    legacy = [
        v for v in patterns.values() if v["kind"] == "pattern" and not v["children"]
    ]
    direct = {
        "9cb623",
        "e8843d",
        "c4add0",
        "c5903d",
        "67295b",
        "fbeecc",
        "d31c0e",
        "9795d8",
        "08649f",
    }
    aliases = {
        "lighting/addressable",
        "lighting/addressable_led",
        "lighting_shield/addressable",
    }
    rows = []
    for v in sorted(legacy, key=lambda v: v["id"]):
        path = clean(v["path"])
        old = v["path"][-1]
        keys = [q["board"] for q in v["examples"]]
        rows.append(
            dict(
                public_id=v["id"],
                old_path="/".join(v["path"][1:]),
                vendor_filter=old if old in vendors else "",
                path_without_vendor=path,
                proposed_alias="lighting/addressable_led" if path in aliases else "",
                action="check evidence per board"
                if path in aliases or direct.intersection(keys)
                else "review role and facets",
                boards=len(keys),
                examples=" ".join(keys),
            )
        )
    assert len(set(k for r in rows for k in r["examples"].split())) == 1873
    table("pattern-paths.csv", rows)
    triage = []
    for k, v in by.items():
        found = [x for x in v if "addressable" in x["path"]]
        if not found:
            continue
        d = get(k)
        a = clean(d["pattern_path"])
        outcome = "investigate role"
        if a in aliases or k in direct:
            outcome = "propose lighting/addressable_led"
        elif k == mcu:
            outcome = "retain MCU breakout, onboard pixel"
        elif a.startswith("lighting_controller") or k in ("400ede", "f8ff1a"):
            outcome = "check controller or translator"
        elif k in ("eb3fd2", "b20c55"):
            outcome = "review main job against input or USB function"
        note = d["observations"]
        if k == one:
            note = "JP1.2 feeds U1.4 DIN. U1.2 DOUT feeds JP2.2. Supply and ground on both headers. C1 spans VCC and GND."
        if k == "e8843d":
            note = "JP5 and JP6 expose DI1 to D1 DIN. JP1 and JP2 expose D1 DOUT as DO1. JP3 and JP4 supply return and power."
        if k == mcu:
            note = "IC1.8 drives LED1.1 on NEOPIX. LED1.3 has no connected output. USB, programming and host I/O support the MCU breakout role."
        triage.append(
            dict(
                short=k,
                project=boards[k]["project_id"],
                status=boards[k]["status"],
                previous=a,
                review=outcome,
                blocks=" ".join(x["block"] for x in found),
                roles=" ".join(sorted(set(x["path"] for x in found))),
                observations=note,
                open_question=" | ".join(d["issues"]),
                explorer=link(k, found[0]["block"]),
            )
        )
    table("pixel-review.csv", sorted(triage, key=lambda r: (r["review"], r["short"])))
    print(
        len(legacy),
        len({r["path_without_vendor"] for r in rows}),
        len(triage),
        collections.Counter(r["review"] for r in triage),
    )

    pattern = ["board_pattern", "lighting", "addressable_led"]

    def nav(p):
        if p[0] != "board_pattern":
            assert (Path("navigation").joinpath(*p) / "README.md").is_file(), p
        return PROJECT_URL + "/tree/main/navigation/" + "/".join(p)

    def pathdata(p):
        from ..examples.working import canonical, lookup
        from ..patterns.identity import technical
        address = lookup().get("_".join(p))
        if address:
            p = list(canonical(p))
        elif p[0] == "board_pattern":
            p = technical(p)
        links = [dict(name=v, url=nav(p[: i + 1])) for i, v in enumerate(p)]
        if address:
            links.append(dict(name=address.split("/")[-1],url=PROJECT_URL+"/tree/main/parts/"+address))
        return links

    schemes = {
        one: [
            ("Light output", "indicator", "1 addressable pixel", [(3, "WS2812B")]),
            (
                "Connections",
                "connector",
                "Data in & out",
                [(1, "Input"), (2, "Output")],
            ),
            ("Power", "power_supply", "Bypass only", [(4, "Bypass")]),
        ],
        ring: [
            (
                "Light output",
                "indicator",
                "12 addressable pixels",
                [(1, "Pixel chain")],
            ),
            (
                "Connections",
                "connector",
                "Data & supply",
                [(2, "Input"), (3, "Output"), (4, "VDD"), (5, "GND")],
            ),
            (
                "Power",
                "power_supply",
                "8 bypass capacitors",
                [(i, "Bypass") for i in range(6, 14)],
            ),
        ],
        mcu: [
            ("Controller", "controller", "CH552", [(5, "CH552")]),
            (
                "Power",
                "power_supply",
                "5 V to 3.3 V",
                [(7, "Diode"), (6, "Regulator"), (11, "Bypass")],
            ),
            (
                "Connections",
                "connector",
                "USB, I²C & I/O",
                [(1, "USB-C"), (4, "STEMMA QT"), (8, "I/O A"), (9, "I/O B")],
            ),
            ("Programming", "programming", "Reset & boot", [(2, "Reset"), (3, "Boot")]),
            ("Indicator", "indicator", "1 onboard pixel", [(10, "Pixel")]),
            (
                "Test",
                "test",
                "4 contacts",
                [(12, "GND"), (13, "+5 V"), (14, "Reset"), (15, "D+")],
            ),
        ],
    }
    descs = {
        one: "JP1.2 supplies data to U1.4. U1.2 sends it on to JP2.2. Both headers carry VCC and ground. C1 bypasses the supply. There is no regulator.",
        ring: "JP1 feeds LED1. Eleven links carry data to LED12 and JP2. JP3 and JP4 supply VDD and ground. Eight capacitors share the rails.",
        mcu: "USB and programmable I/O serve IC1. Its pin 8 drives LED1 on NEOPIX. The pixel is an indicator. D1 feeds +5 V from VBUS and U1 produces 3.3 V.",
    }

    def build(k):
        d = docs[k]
        matches = examples(d)
        accepted = [v["path"] for v in matches if v["qualifies"]]
        assert len(accepted) == 1, matches
        from ..patterns.classification.working import membership
        patternpath = membership()[k]
        focus = {one: "B3", ring: "B1", mcu: "B5"}[k]
        obj = dict(
            matches=matches,
            title=names[k],
            vendor=d["owner"],
            claim=descs[k],
            pattern=pathdata(patternpath),
            previous=[dict(name=v, url=nav(patternpath)) for v in d["pattern_path"]],
            id=boards[k]["project_id"],
            host=link(k),
            target=focus,
            modules=[],
            blocks={},
            total=len(d["components"]),
        )
        seen = []
        used = []
        for name, role, label, blocks in schemes[k]:
            mod = dict(
                name=name,
                role=role,
                detail=label,
                nav=pathdata(["functional_block", role]),
                ids=[],
            )
            for n, bname in blocks:
                bid = "B" + str(n)
                b = next(b for b in d["blocks"] if b["id"] == bid)
                used.append(bid)
                mod["ids"].append(bid)
                p = b["design_path"]
                assert "_".join(p) == b["part_id"]
                comp = []
                for r in [b["primary"], *b["supporting"]]:
                    c = d["components"][r]
                    seen.append(r)
                    comp.append(
                        dict(
                            ref=r,
                            value=c["value"],
                            part=c.get("oomp_id"),
                            taxonomy=taxonomy(c.get("oomp_id")),
                            pins=" · ".join(
                                str(q["pin"]) + " " + str(q["net"] or "—")
                                for q in c["pins"]
                            ),
                        )
                    )
                obj["blocks"][bid] = dict(name=bname, nav=pathdata(p), parts=comp)
            obj["modules"].append(mod)
        assert sorted(used) == sorted(b["id"] for b in d["blocks"]) and sorted(
            seen
        ) == sorted(d["components"])
        return obj

    assert (
        net(mcu, "D1", "A") == "VBUS"
        and net(mcu, "D1", "C") == net(mcu, "U1", "1") == "+5V"
        and net(mcu, "U1", "5") == "3.3V"
    )
    payload = {k: build(k) for k in schemes}
    print([(k, v["vendor"], v["total"]) for k, v in payload.items()])

    template = Path(__file__).with_name("template.html").read_text(encoding="utf8")
    save(
        "explorer.html",
        template.replace("__DATA__", json.dumps(payload).replace("<", r"\u003c")),
    )
