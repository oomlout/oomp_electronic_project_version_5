"""One primary pattern per project. Keep frozen source names for lookup."""

from ...common.working import CONFIG, read


def membership():
    result = {}
    for name, boards in read(CONFIG / "pattern_membership.yaml").items():
        path = ["board_pattern"] + ([] if name == "review" else name.split("/"))
        for code in boards:
            if code in result:
                raise ValueError(f"Duplicate pattern assignment {code}")
            result[code] = path
    return result


def canonical_block(path):
    """Normalize names at a complete level, never inside a manufacturer ID."""
    values = list(path)
    if values[:3] == ["functional_block", "display", "eink"]:
        values[2] = "e_paper"
    if values[:3] == ["functional_block", "lighting", "addressable"]:
        values[2] = "addressable_led"
    return tuple(values)


def facets(source):
    levels = source[1:]
    values = set()
    for level in levels:
        for item in level.split("_"):
            if item in {"breakout", "shield", "adapter", "array", "evaluation",
                        "interface", "module", "i2c", "spi", "uart", "usb"}:
                values.add(item)
    return sorted(values)
