from mcp_server.inspection.working import project


def working(identifier: str) -> dict:
    """Open the local KiCad project for read-only inspection. Return PCB and schematic paths, design rules, via and track presets and net classes."""
    return project(identifier)
