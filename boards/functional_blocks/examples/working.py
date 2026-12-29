"""Publish reusable functions as parts and concrete designs as numbered examples."""

from collections import defaultdict, Counter
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
import argparse, json, os, re, html
from project_config import ROOT, PAGES_URL
from ..common.working import CONFIG, REPORT, LIB, read
from ..patterns.classification.working import canonical_block

CAT = REPORT / "harvest/catalogue"
NUMBERS = CONFIG / "example_numbers.json"
WORK = ROOT / "data_not_in_git/functional_block_examples"
PARTS = ROOT / "parts"
NAV = ROOT / "navigation"
MAKERS = frozenset(
    "adafruit sparkfun sparkfun_x dangerousprototypes electrolama hanqaqa jedp soldered_electronics".split()
)
PILOT = LIB / "index.yaml"


def require(ok, message):
    if not ok:
        raise ValueError(str(message))


def canonical(path):
    """Only strip the maker and its provenance suffix. Keep all earlier attributes."""
    require(
        path
        and path[0] == "functional_block"
        and all(re.fullmatch("[a-z0-9_]+", s) for s in path),
        path,
    )
    pos = [i for i, v in enumerate(path) if v in MAKERS]
    # New publishers have an explicit provenance pair beside a board hash.
    # Only remove that pair when the tag agrees with the publisher prefix.
    if not pos and len(path)>=5 and re.fullmatch(
            re.escape(path[-2][:4])+r"_[0-9a-f]{6}(?:_b[0-9]+(?:_revision_[0-9]+)?)?",path[-1]):
        pos=[len(path)-2]
    require(len(pos) == 1 and 2 < pos[0] < len(path) - 1, path)
    return canonical_block(path[: pos[0]])


def uid(path):
    return "_".join(path)


def read_json(file):
    return json.loads(file.read_bytes())


def encode(data):
    return (json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n").encode()


def numbered(paths, prior):
    """Append to each family independently. A missing design keeps its reservation."""
    table = dict(prior)
    retired = read_json(CONFIG / "retired_block_examples.json")
    last = Counter()
    require(len(set(table.values())) == len(table), "duplicate example address")
    for name, rel in table.items():
        m = re.fullmatch(
            r"(functional_block_[a-z0-9_]+)/example/example_([0-9]{4,})", rel
        )
        require(m and (name.startswith(m[1] + "_") or
                name in paths and uid(canonical(paths[name])) == m[1]) and int(m[2]) > 0, (name, rel))
        last[m[1]] = max(last[m[1]], int(m[2]))
    for name, path in sorted(paths.items()):
        require(uid(path) == name, (name, path))
        family = uid(canonical(path))
        if name not in table or table[name].split("/")[0] != family:
            if name in table:
                require(retired.get(table[name]) == name, "changed parent " + name)
            last[family] += 1
            table[name] = f"{family}/example/example_{last[family]:04d}"
    return table


@lru_cache(None)
def lookup():
    return read_json(NUMBERS) if NUMBERS.is_file() else {}


def relative(name):
    if name == "functional_block_display_eink":
        return "functional_block_display_e_paper"
    if name == "functional_block_lighting_addressable" or name in {
        "functional_block_lighting_addressable_" + chip for chip in ("ws2812b", "ws2812", "apa102")
    }:
        return name.replace("lighting_addressable", "lighting_addressable_led")
    if not name.startswith("functional_block_") or not NUMBERS.exists():
        return name
    if name in lookup():
        return lookup()[name]
    # A historic maker or product-line branch resolves to its nearest function.
    for maker in sorted(MAKERS, key=len, reverse=True):
        if ("_" + maker + "_") in (name + "_"):
            return relative((name + "_").split("_" + maker + "_", 1)[0])
    return name


def folder(name):
    return PARTS / relative(name)


def load_sources():
    pilots = read_json(REPORT / "block_search.json")
    pilot_info = {}
    for name in {v["part"] for v in pilots}:
        source = read(LIB / name / "working.yaml")
        path = [
            source[f"taxonomy_{i}"] for i in range(1, 16) if source.get(f"taxonomy_{i}")
        ]
        for placement in source["layouts"]:
            for e in placement["examples"]:
                pilot_info[e["project"], e["block"]] = (
                    path,
                    placement["placement_key"],
                )
    for x in pilots:
        path, key = pilot_info[x["board"], x["block"]]
        x.update(taxonomy=path, signatures={"placement": key}, review="pilot")
    return pilots + read_json(CAT / "search.json")


def clean(s):
    return (
        html.escape(str(s or ""), quote=False)
        .replace("|", "&#124;")
        .replace("\n", " ")
        .replace("[", "&#91;")
        .replace("]", "&#93;")
    )


def link(src, dest):
    return os.path.relpath(dest, src).replace("\\", "/")


def title(s):
    labels = {"mcu":"MCU", "gnss":"GNSS", "e_paper":"E-paper", "addressable_led":"Addressable LED",
              "usb_uart":"USB to UART", "adc_dac":"ADC and DAC", "oled":"OLED", "tft":"TFT", "lcd":"LCD",
              "ch55":"CH55 series", "led_matrix":"LED matrix", "dvi":"DVI", "hdmi":"HDMI", "avr":"AVR"}
    if s in labels:
        return labels[s]
    if s in ("adc", "dac", "gpio", "jst", "spi", "swd", "uart", "isp", "jtag", "rf"):
        return s.upper()
    return (
        s.replace("_", " ")
        .capitalize()
        .replace("I2c", "I²C")
        .replace("Usb", "USB")
        .replace("Ch552", "CH552")
        .replace("Ap2112k", "AP2112K")
        .replace("3 3 volt", "3.3 V")
    )


def group_layouts(hits):
    groups = defaultdict(list)
    for h in hits:
        groups[h["layout"], h["signatures"]["placement"]].append(h)
    names = Counter(k for k, sig in groups)
    return [
        (k if names[k] == 1 else k + "_" + sig, sig, rows)
        for (k, sig), rows in sorted(groups.items())
    ]


def dataset():
    hits = defaultdict(list)
    paths = {}
    families = {}
    children = defaultdict(set)
    direct = defaultdict(list)
    seen = set()
    for h in load_sources():
        pair = h["board"], h["block"]
        require(pair not in seen, pair)
        seen.add(pair)
        k = h["part"]
        require(paths.setdefault(k, tuple(h["taxonomy"])) == tuple(h["taxonomy"]), k)
        hits[k].append(h)
    nums = numbered(paths, read_json(NUMBERS) if NUMBERS.exists() else {})
    for name, path in paths.items():
        parent = canonical(path)
        for i in range(1, len(parent) + 1):
            prefix = parent[:i]
            require(families.setdefault(uid(prefix), prefix) == prefix, prefix)
            if i > 1:
                children[uid(prefix[:-1])].add(uid(prefix))
        direct[uid(parent)].append(name)
    require(not (hits.keys() & families.keys()), "part and example overlap")
    for keys in direct.values():
        keys.sort(key=lambda k: int(nums[k].rsplit("_", 1)[1]))
    return hits, paths, families, children, direct, nums


def summary(data):
    hits, paths, families, children, direct, nums = data
    return dict(
        parts=len(families),
        parents=len(direct),
        designs=len(paths),
        layouts=sum(len(group_layouts(v)) for v in hits.values()),
        instances=sum(map(len, hits.values())),
        shared=sum(len({h["board"] for h in v}) > 1 for v in hits.values()),
    )


def write(file, content, verify=False):
    new = content if isinstance(content, bytes) else content.encode("utf8")
    if file.is_file():
        old = file.read_bytes()
        if old.replace(b"\r\n", b"\n") == new.replace(b"\r\n", b"\n"):
            return 0
        if (
            file.suffix == ".md"
            and b"<!-- block-examples:end -->" in old
            and b"<!-- block-examples:end -->" in new
        ):
            start, end = (
                b"<!-- block-examples:start -->",
                b"<!-- block-examples:end -->",
            )
            require(old.count(start) == old.count(end) == 1, file)
            new = (
                old.split(start)[0]
                + start
                + new.split(start)[1].split(end)[0]
                + end
                + old.split(end)[1]
            )
            if old.replace(b"\r\n", b"\n") == new.replace(b"\r\n", b"\n"):
                return 0
    if verify:
        raise ValueError("out of date " + str(file))
    file.parent.mkdir(exist_ok=True, parents=True)
    if file.is_relative_to(WORK):
        file.write_bytes(new)
        return 1
    temp = file.with_name(file.name + ".square_tmp")
    temp.write_bytes(new)
    os.replace(temp, file)
    return 1


def md(body):
    return (
        "<!-- block-examples:start -->\n"
        + body.strip()
        + "\n<!-- block-examples:end -->\n"
    )


def entry(data, name):
    from ..circuits.working import REGULATORS, description, published

    circuits = published()
    notes = []
    hits, paths, families, children, direct, nums = data
    family, _, ex = nums[name].split("/")
    path = paths[name]
    rows = hits[name]
    parent = families[family]
    converter = parent[1] == "power_supply" and parent[2] in REGULATORS
    original = path[len(parent) :]
    layouts = group_layouts(rows)
    record = dict(
        kind="example",
        parent=family,
        example=ex,
        legacy_id=name,
        source=list(original),
        layouts=[],
    )
    lines = [
        f"# {clean(rows[0]['role'])} · Example {int(ex[8:])}",
        "",
        f"[{family}](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)",
        "",
        "Source · " + " / ".join(original),
        "",
        "| Board | Block | Layout | References | Review |",
        "|---|---|---|---|---|",
    ]
    for label, sig, items in layouts:
        occurrences = []
        for h in items:
            board = h["board"]
            bid = h["block"]
            occurrences.append(
                dict(
                    board=board,
                    project=h["project"],
                    block=bid,
                    layout=h["layout"],
                    references=h["references"],
                    review=h["review"],
                    analysis=h["analysis"],
                )
            )
            circuit = circuits.get(board, {})
            caps = circuit.get("support", {}).get(bid, [])
            if caps or (converter and bid in circuit.get("names", {})):
                identity = circuit["names"][bid]
                occurrences[-1].update(circuit=identity, bypass=caps)
                if caps:
                    record["bypass_family"] = "functional_block_power_supply_bypass"
                if not notes:
                    lines[0] = (
                        f"# {clean(identity['name'])} · {clean(identity['model'])} · Example {int(ex[8:])}"
                    )
                    notes.extend(
                        [
                            "",
                            "## Bypass capacitors",
                            "",
                            f'[<img src="circuit.svg" width="540" alt="Circuit on {board} {bid}">](circuit.svg)',
                            "",
                            f"Diagram from {board} · {bid}. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.",
                            "",
                            "| Board | Owner and pin | Connection | Source block |",
                            "|---|---|---|---|",
                        ]
                    )
                if not caps:
                    notes.append(
                        f"| {board} | {clean(identity['ref'])} | No bypass capacitor assigned from the available evidence | {bid} |"
                    )
                for c in caps:
                    notes.append(
                        f"| {board} | {clean(c['owner'])} · {clean(c['supply_pin'])} | {clean(description(c))} | [{c['source_block']}]({PAGES_URL}/functional_blocks/squares/?board={board}&block={c['source_block']}) |"
                    )
            elif h.get("expansion") and bid in circuit.get("names", {}):
                identity=circuit["names"][bid]
                occurrences[-1].update(circuit=identity,bypass=[])
                if not notes:
                    label_text=clean(identity["name"])
                    model=clean(identity.get("model") or "")
                    lines[0]=f"# {label_text} · Example {int(ex[8:])}"
                    notes.extend(["", "## Circuit", "",
                        f'[<img src="circuit.svg" width="540" alt="{label_text} on {board} {bid}">](circuit.svg)',
                        "",f"Shown on [{board}](../../../{h['project']}/README.md#inside-the-board) · {bid} · {model}",""])
            where = f"[{label}]({label}/README.md)" if len(layouts) > 1 else label
            lines.append(
                f"| [{clean(h['title'])} · {board}](../../../{h['project']}/README.md#inside-the-board) | [{bid}]({PAGES_URL}/functional_blocks/squares/?board={board}&block={bid}) | {where} | {', '.join(clean(r) for r in h['references'])} | {clean(h['review'])} |"
            )
        record["layouts"].append(
            dict(name=label, placement=sig, occurrences=occurrences)
        )
    lines += notes
    lines += [
        "",
        "## Components",
        "",
        ", ".join(
            f"[{clean(s)}](https://oom.lt/{s})"
            if re.fullmatch(r"electronic_[a-z0-9_]+", str(s))
            else clean(s)
            for s in rows[0]["components"]
        )
        or "See the board record.",
        "",
        f"First listed board · [{rows[0]['board']} analysis](../../../../{rows[0]['analysis']})",
        "",
        "Previous design ID · " + f"\x60{name}\x60",
    ]
    return record, md("\n".join(lines))


def family_files(data, name):
    from ..reading.working import explanation
    from ..circuits.working import published

    hits, paths, families, children, direct, nums = data
    parent = families[name]
    designs = direct.get(name, [])
    child = sorted(children.get(name, []))
    count = sum(len(hits[k]) for k in designs)
    label = title(parent[-1]) if len(parent) > 1 else "Functional blocks"
    lines = [
        "# " + label,
        "",
        " / ".join(
            f"[{p}](../{uid(parent[: i + 1])}/README.md)" for i, p in enumerate(parent)
        ),
        "",
    ]
    if explanation(parent):
        lines.extend([explanation(parent), ""])
    if parent[:2] == ("functional_block", "connector"):
        lines.extend(
            [
                f"[Browse connectors by use, pitch and rows]({link(PARTS / name, NAV / 'functional_block/connector/README.md')})",
                "",
            ]
        )
    if designs:
        lines += [
            f"**{len(designs):,} {'design' if len(designs) == 1 else 'designs'}** · {count:,} {'use' if count == 1 else 'uses'} · [Browse numbered examples](example/README.md)",
            "",
        ]
        first = next(
            (
                k
                for k in designs
                if any(
                    row["block"] in published().get(row["board"], {}).get("support", {})
                    for row in hits[k]
                )
            ),
            None,
        )
        if first:
            ex = nums[first].split("/")[-1]
            lines.extend(
                [
                    f'[<img width="500" src="example/{ex}/circuit.svg" alt="Circuit from {ex}">](example/{ex}/README.md)',
                    "",
                ]
            )
    if child:
        lines += ["## More specific functions", ""]
        for n in child:
            lines.append(f"- [{title(families[n][-1])}](../{n}/README.md)")
        lines.append("")
    if designs:
        lines += ["## Examples", ""]
        for k in designs[:5]:
            x = hits[k][0]
            example = nums[k].split("/")[-1]
            lines.append(
                f"- [{example}](example/{example}/README.md) · {clean(x['title'])} · {x['block']}"
            )
        if len(designs) > 5:
            lines += ["", f"[All {len(designs):,} examples](example/README.md)"]
        lines.append("")
    lines += ["[Record](working.yaml) · [AI notes](README_AI.md)"]
    rec = dict(
        id=name,
        kind="family",
        path=parent,
        name_readable=label,
        children=child,
        ideal=None,
        example_count=len(designs),
        occurrence_count=count,
        **{"taxonomy_" + str(i + 1): v for i, v in enumerate(parent)},
    )
    yield "working.yaml", encode(rec)
    yield "README.md", md("\n".join(lines))
    yield (
        "README_AI.md",
        md(
            f"# {name}\n\nRead [working.yaml](working.yaml) for child functions. Example numbers are local to their parent and permanent. Each example record lists its source identity, layout signatures, board IDs, block references and analysis paths. Count a board once per query. A reviewed circuit does not imply tested hardware."
        ),
    )
    if not designs:
        return
    head = [
        f"# {label} examples",
        "",
        f"[Parent function](../README.md) · {len(designs):,} distinct designs · {count:,} occurrences",
        "",
    ]
    table = [
        "| Example | Source board | Maker | Placements | Uses |",
        "|---|---|---|---:|---:|",
    ]
    entries = []
    for k in designs:
        x = hits[k][0]
        ex = nums[k].split("/")[-1]
        entries.append(
            f"| [{ex}]({ex}/README.md) | {clean(x['title'])} · {x['board']} | {paths[k][len(parent)]} | {len(group_layouts(hits[k]))} | {len(hits[k])} |"
        )
    if len(entries) <= 200:
        head += table + entries
    else:
        for i in range(0, len(entries), 200):
            batch = entries[i : i + 200]
            file = f"page_{i // 200 + 1:03d}.md"
            first, last = [
                nums[k].split("/")[-1]
                for k in (designs[i], designs[i + len(batch) - 1])
            ]
            head.append(f"- [{first} to {last}]({file})")
            yield (
                "example/" + file,
                md(
                    "\n".join(
                        [
                            "# " + label,
                            "",
                            "[All example ranges](README.md)",
                            "",
                            *table,
                            *batch,
                        ]
                    )
                ),
            )
    yield "example/README.md", md("\n".join(head))


def publish(data, root, verify=False, selected=None, workers=12, only_examples=None):
    from ..circuits.working import published
    from ..circuits.diagram import example_svg

    published()
    hits, paths, families, children, direct, nums = data
    subset = set(selected) if selected else set(families)
    require(subset <= families.keys(), subset - families.keys())

    def parent(name):
        return sum(
            write(root / name / f, c, verify) for f, c in family_files(data, name)
        )

    def example(name):
        rec, doc = entry(data, name)
        out = root / nums[name]
        changed = write(out / "working.yaml", encode(rec), verify) + write(
            out / "README.md", doc, verify
        )
        first = next(
            (
                hit
                for layout in rec["layouts"]
                for hit in layout["occurrences"]
                if hit.get("circuit")
            ),
            None,
        )
        if first:
            image = example_svg(
                canonical(paths[name]), first["circuit"], first["bypass"]
            )
            changed += write(out / "circuit.svg", image, verify)
        if len(rec["layouts"]) > 1:
            for layout in rec["layouts"]:
                key = layout["name"]
                require(re.fullmatch("[a-z0-9_]+", key), key)
                notes = [
                    f"# {key}",
                    "",
                    "[Back to example](../README.md)",
                    "",
                    "Placement signature · " + layout["placement"],
                    "",
                ]
                for hit in layout["occurrences"]:
                    notes.append(
                        f"- [{hit['board']} · {hit['block']}](../../../../../{hit['analysis']}) · "
                        + ", ".join(clean(r) for r in hit["references"])
                    )
                changed += write(out / key / "README.md", md("\n".join(notes)), verify)
        return changed

    with ThreadPoolExecutor(workers) as pool:
        total = sum(pool.map(parent, sorted(subset)))
        examples = [k for n in sorted(subset) for k in direct.get(n, [])]
        if only_examples is not None:
            require(set(only_examples)<=set(examples), "Missing selected example")
            examples = [name for name in examples if name in only_examples]
        for i, n in enumerate(pool.map(example, examples), 1):
            total += n
            if i % 5000 == 0:
                print(i, "examples processed", flush=True)
    print(total, "files changed", flush=True)
    return total


def refresh(verify=False, pilot_ids=None):
    from .navigation import navigation

    data = dataset()
    if pilot_ids is not None:
        require(pilot_ids <= data[1].keys(), "pilot missing from index")
        selected = {uid(canonical(data[1][k])) for k in pilot_ids}
        require(
            all(lookup().get(k) == data[-1][k] for k in pilot_ids),
            "register new examples first",
        )
        publish(data, PARTS, verify, selected)
        return
    require(NUMBERS.exists(), "install example numbers before refreshing")
    write(NUMBERS, encode(data[-1]), verify)
    lookup.cache_clear()
    publish(data, PARTS, verify)
    navigation(data, check=verify)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "action", choices=["plan", "trial", "prepare", "build", "check"]
    )
    args = parser.parse_args()
    data = dataset()
    print(summary(data), flush=True)
    if args.action == "plan":
        return
    if args.action == "trial":
        selected = [
            "functional_block_controller_microcontroller_ch552",
            "functional_block_power_supply_linear_regulator_ap2112k",
            "functional_block_power_supply_linear_regulator_3_3_volt_ap2112k",
            "functional_block_programming_reset",
        ]
        publish(data, WORK / "trial", selected=selected)
        publish(data, WORK / "trial", selected=selected, verify=True)
        return
    if args.action == "prepare":
        publish(data, WORK / "new")
        write(WORK / "numbers.json", encode(data[-1]))
        return
    require(NUMBERS.is_file(), "Run the migration before refreshing published data")
    verify = args.action == "check"
    publish(data, PARTS, verify)
    write(NUMBERS, encode(data[-1]), verify)
    if verify:
        actual = {
            x.name
            for x in PARTS.iterdir()
            if x.name.startswith("functional_block") and x.is_dir()
        }
        require(actual == set(data[2]), "top-level functional parts differ")


if __name__ == "__main__":
    main()
