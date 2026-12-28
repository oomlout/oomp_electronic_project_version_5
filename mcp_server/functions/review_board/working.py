from mcp_server.catalog.working import resolve

PROMPT = True


def working(identifier: str) -> str:
    """Review a reference design using measured traces, images and component evidence."""
    key = resolve(identifier)["id"]
    return (f"Study reference board {key}. Use get_board_blocks for its pattern, review gaps and block IDs. "
            "Inspect the functional_blocks image with get_board_image. Use the terminals view to check "
            "shared components. Find a comparable example using search_board_patterns or search_functional_blocks "
            "and compare the two with compare_functional_blocks. Use get_board, get_kicad_project and get_components to establish "
            "the stack, parts and project settings. Check get_schematic for available sheets and use "
            "get_schematic_symbols, get_schematic_circuit and get_schematic_net to follow an interface. "
            "Read nearby notes and inspect a get_schematic_image crop. Cross-check assignments using "
            "compare_schematic_pcb. Use get_routing and get_connections on the confirmed PCB net. "
            "Inspect its exact net geometry with get_net_route, measure_route and get_board_image on each relevant "
            "copper layer. Separate measured dimensions, layout observations and design hypotheses. Report missing "
            "zone fills and uncertain connections, then compare with another matching board. Do not assume that "
            "the example passed DRC, meets a current rating or implements a verified impedance.")
