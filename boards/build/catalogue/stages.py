"""Dependency order shared by normal, assets-only and catalogue-only builds."""

from pathlib import Path
from xml.etree import ElementTree

from boards.board_atlas.files import ROOT, publish
from boards.functional_blocks.examples import working as examples


def register():
    # The viewer and both publishers must resolve new designs identically.
    data = examples.dataset()
    if not examples.NUMBERS.is_file():
        raise FileNotFoundError(examples.NUMBERS)
    examples.write(examples.NUMBERS, examples.encode(data[-1]))
    examples.lookup.cache_clear()
    print(examples.summary(data), flush=True)


def refresh_mcp():
    import json

    from boards.board_atlas.files import INDEX
    from mcp_server.catalog.working import refresh

    refresh()
    data = json.loads(INDEX.read_bytes())
    if data["errors"]:
        raise ValueError(data["errors"][:3])
    print(len(data["boards"]), "boards in local MCP index", flush=True)


def functions():
    from boards.functional_blocks.circuits.working import published

    published.cache_clear()
    examples.refresh()


def verify_patterns():
    from boards.functional_blocks.pattern_examples.working import tree

    for path in tree()[0]:
        file = ROOT / "parts" / "_".join(path) / "pattern.svg"
        graphic = ElementTree.parse(file)
        if "PATTERN" not in set(graphic.getroot().itertext()):
            raise ValueError(file)


def overview():
    from boards.board_atlas.categories.working import index

    index.cache_clear()
    data = index()
    totals = data["categories"]
    families = ["interface", "connector_standard", "form_factor", "component_role"]
    count = sum(bool(row["examples"]) for row in data["boards"].values())
    roles = sum(
        1
        for k in totals
        if k.startswith("component_role_")
        and not any(n.startswith(k + "_") for n in totals)
    )
    lines = [
        "## [Explore the board catalogue](navigation/README.md)",
        "",
        f"Browse {len(data['boards']):,} projects. The CAD and project records support at least one of these classifications for {count:,} boards. One board can appear in several groups.",
        "",
        "| Browse by | Boards | Design question | Example |",
        "|---|---:|---|---|",
    ]
    questions = [
        "Which signals carry the data?",
        "How are power and data arranged?",
        "Which mechanical layout should I check?",
        "What does this component do?",
    ]
    links = [
        ("I²C", "interface_digital_i2c", "d42e21"),
        ("Qwiic", "connector_standard_i2c_qwiic", "a1aca7"),
        ("Uno header banks", "form_factor_arduino_uno", "c0e8d2"),
        (
            "Regulator input capacitor",
            "component_role_power_supply_input_bypass_capacitor",
            "d42e21",
        ),
    ]
    by_short = {v["short"]: v for v in data["boards"].values()}
    for family, question, (name, key, short) in zip(
        families, questions, links, strict=True
    ):
        target = by_short.get(short, {}).get("examples", {}).get(key, key)
        if not (ROOT / "parts" / target / "README.md").is_file():
            raise FileNotFoundError(target)
        lines.append(
            f"| [{totals[family]['name']}](parts/{family}/README.md) | {totals[family]['boards']:,} | {question} | [{name}](parts/{target}/README.md) |"
        )
    lines += [
        "",
        "[![Board outlines, named contacts and component roles](report/board_atlas/categories.png)](report/board_atlas/categories.png)",
        "",
        "[Filter and compare boards](report/board_atlas/catalogue.md) · [Documentation coverage](report/board_atlas/README.md)",
        "",
        f"The [{roles} role sketches](report/board_atlas/component_roles.png) illustrate typical circuits. Board examples list the actual reference, pins and nets in Markdown. Check fit, voltage and pin order before reusing a design.",
    ]
    replace_section(ROOT / "README.md", "\n".join(lines))


def replace_section(path, content):
    start = "<!-- atlas-overview:start -->"
    end = "<!-- atlas-overview:end -->"
    old = path.read_text(encoding="utf8")
    if (
        old.count(start) != 1
        or old.count(end) != 1
        or old.index(start) > old.index(end)
    ):
        raise ValueError(f"Expected one marked atlas overview in {path}")
    new = (
        old.partition(start)[0]
        + start
        + "\n"
        + content.strip()
        + "\n"
        + end
        + old.partition(end)[2]
    )
    if old != new:
        publish(path, new)


def pipeline(root, rows):
    if Path(root) != ROOT:
        raise ValueError("Run from the project checkout")
    fb = "boards.functional_blocks."
    yield "Rank projects by component match coverage", ("boards.build.matches.index.working",)
    yield "Reindex saved boards for the atlas", refresh_mcp
    yield "Register technical functions and stable example IDs", register
    yield (
        "Draw reconciled project diagrams and pilot comparisons",
        ("boards.build.catalogue.diagrams",),
    )
    yield "Refresh the reviewed pattern examples", (fb + "pattern_preview.working",)
    yield "Build the circuit and pattern index", (fb + "squares.working",)
    yield "Generate numbered circuits, diagrams and function navigation", functions
    yield (
        "Generate pattern summaries, example pages and navigation",
        (fb + "pattern_examples.working",),
    )
    yield "Archive retired pattern and block examples", (fb + "patterns.archive.working",)
    yield "Build the reference guides and their contact sheet", pilot
    yield (
        "Generate classifications, examples, board squares and Markdown",
        ("boards.board_atlas.working", "survey"),
    )
    yield "Publish local circuit browsing tables", (fb + "squares.navigation",)
    yield (
        "Generate comparison artwork and contact sheets",
        (fb + "summary_preview.working",),
    )
    yield "Refresh the top-level Markdown overview", overview
    yield (
        "Check project diagrams, patterns and example references",
        (fb + "squares.check",),
    )
    yield "Check pattern graphics", verify_patterns
    yield (
        "Reconcile navigation and check local destinations",
        ("boards.build.navigation.working",),
    )
    yield (
        "Check the atlas, generated examples and links",
        ("boards.board_atlas.working", "verify"),
    )
    yield (
        "Audit board assets, reference PDFs and original hashes",
        ("boards.verification.working",),
    )


def pilot():
    from boards.board_atlas.draw import pilot as draw

    draw()
