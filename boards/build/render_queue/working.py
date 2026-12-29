"""Persist render requests in the same atomic local ledger as published matches."""

from kicad_agents.render_cache import decisions, placement_key
from kicad_agents.work_queue import load_json, progress, save_json

PENDING = "render_pending"


def ledger(board):
    return board / "data_not_in_git/published_sha256.json"


def plan(board, state, report, analysis):
    """Prefer the last rendered placements. Fall back to the last published matches."""
    checkpoint = load_json(board / "data_not_in_git/render_state.json", {})
    inputs = checkpoint.get("inputs", {})
    reason = state.get(PENDING)
    if inputs.get("placements") and checkpoint.get("image"):
        placements, _ = placement_key(load_json(analysis)["components"])
        if inputs.get("pcb") != report["pcb_sha256"]:
            reason = "PCB changed"
        elif inputs["placements"] != placements:
            reason = "component placements changed"
        elif (board / "oomp_normalized/presentation/images/pcb_studio.png").is_file():
            # A second match can undo a change before Blender runs.
            reason = None
        else:
            reason = "missing studio image"
    elif not reason:
        old = load_json(board / "oomp_normalized/oomp/matches.json", {})
        if "references" not in old:
            reason = "first match"
        elif old.get("pcb_sha256", report["pcb_sha256"]) != report["pcb_sha256"]:
            reason = "PCB changed"
        elif decisions(old["references"]) != decisions(report["references"]):
            reason = "component matches changed"
    if reason:
        state[PENDING] = reason
    else:
        state.pop(PENDING, None)


def complete(board):
    path = ledger(board)
    state = load_json(path, {})
    if state.pop(PENDING, None):
        save_json(path, state)
        progress("Render queue cleared for this board", indent=4)


def partition(boards):
    pending, others = [], []
    for board in boards:
        try:
            reason = load_json(ledger(board), {}).get(PENDING)
        except (OSError, ValueError) as exc:
            # A damaged ledger should not prevent other boards from rendering.
            progress(f"Cannot read render queue for {board.name} | {exc}")
            reason = None
        (pending if reason else others).append(board)
    return pending, others


def expansion_only(root, pending):
    """Restrict future rendering to registered linked projects in this expansion."""
    from boards.definitions.working import read, identifier
    selected = []
    for board in pending:
        folder = root / "config/part_details" / board.name
        if not (folder / "functional_blocks.yaml").is_file():
            continue
        meta = read(folder / "working.yaml")
        registration = meta.get("catalogue_expansion", {})
        if not registration.get("linked_cad") or not registration.get("key"):
            continue
        validation = board / "oomp_normalized/oomp/validation.json"
        analysis = board / "oomp_normalized/analysis/functional_blocks.yaml"
        if (identifier(meta) != board.name or load_json(validation, {}).get("status") != "passed"
                or load_json(analysis, {}).get("project_id") != board.name):
            progress("Skipping pending or incomplete linked project " + board.name)
            continue
        selected.append(board)
    return selected


def main():
    import argparse
    from action_run_normalized_eagle import logged_queue
    from project_config import ROOT

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list", action="store_true", help="Show queued boards without rendering")
    parser.add_argument("--expansion-only", action="store_true", help="Use only queued boards from the new linked catalogue")
    args = parser.parse_args()
    boards = sorted(b for b in (ROOT / "parts").glob("oomp_project_*") if b.is_dir())
    pending, _ = partition(boards)
    if args.expansion_only:
        pending = expansion_only(ROOT, pending)
    progress(f"{len(pending)} board{'s' if len(pending) != 1 else ''} queued for rendering")
    if args.list:
        for board in pending:
            progress(f"{board.name} | {load_json(ledger(board), {}).get(PENDING, 'already processed')}", indent=4)
        return 0
    return logged_queue(pending, "render")


if __name__ == "__main__":
    raise SystemExit(main())
