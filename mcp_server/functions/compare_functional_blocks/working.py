from boards.functional_blocks.mcp.detail.working import compare


def working(board_a: str, block_a: str, board_b: str, block_b: str) -> dict:
    """Compare two exact board/block pairs from search_functional_blocks or get_board_blocks.
    Distinguish the function, numbered example, topology, component choices, placement, schematic
    and routing. Missing signatures stay unavailable. Use get_board_blocks for terminal evidence.
    Pass short IDs or full project IDs and local block IDs, e.g. d42e21 B3 and a1aca7 B2.
    """
    return compare(board_a, block_a, board_b, block_b)
