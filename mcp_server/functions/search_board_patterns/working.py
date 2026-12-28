from boards.functional_blocks.mcp.working import search


def working(
    query: str = "",
    group_by: str = "pattern",
    pattern: str = "",
    functions: list[str] | None = None,
    vendor: str = "",
    status: str = "",
    component: str = "",
    offset: int = 0,
    limit: int = 10,
) -> dict:
    """Discover board patterns, co-occurring functions or concrete designs.
    group_by is pattern, function or board. Filter by pattern prefix like sensor_breakout/i2c,
    vendor, complete/partial/non-electrical status, board-wide query words, or an exact indexed
    component token. functions requires ALL listed IDs or paths (e.g. sensor and power_supply)
    on one board. Function groups show other functions on those boards, or blocks containing
    the requested component. Proposed viewer assignments are labelled separately.
    Use get_board_blocks on a result. Page with next_offset and limit 1..50.
    """
    return search(
        query, group_by, pattern, functions, vendor, status, component, offset, limit
    )
