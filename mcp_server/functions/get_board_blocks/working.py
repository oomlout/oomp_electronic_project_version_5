from boards.functional_blocks.mcp.detail.working import get


def working(
    identifier: str,
    block: str = "",
    reference: str = "",
    net: str = "",
    view: str = "",
    offset: int = 0,
    limit: int = 15,
) -> dict:
    """Explain one board's pattern, review gaps and circuit partition by exact full or short ID.
    Omit block to list functions, optionally filtered by exact reference or schematic net.
    For block B1 etc, choose components (default), children (nested roles), nets (peer blocks
    and whole-net mm) or terminals (pin, pad, schematic and PCB nets). Filters on a block
    select terminals. Harvest matches can predate get_components. Use get_board_image with
    layer functional_blocks for the saved diagram. Page with next_offset and limit 1..50.
    """
    return get(identifier, block, reference, net, view, offset, limit)
