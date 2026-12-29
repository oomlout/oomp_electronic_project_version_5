"""Request one fresh match per configured project without deleting published evidence."""

from action_run_normalized_eagle import MATCH_PENDING, ROOT
from boards.build.catalogue.working import inventory
from kicad_agents.work_queue import queue_lock


def request(board):
    scratch = board / "data_not_in_git"
    if not board.is_dir() or not scratch.resolve().is_relative_to(board.parent.resolve()):
        raise ValueError(f"Invalid project directory: {board}")
    with queue_lock(scratch):
        pending = scratch / MATCH_PENDING
        if pending.is_file():
            return False
        pending.touch(exist_ok=False)
        return True


def main():
    boards = [ROOT / "parts" / row["project_id"] for row in inventory(ROOT)]
    added = sum(request(board) for board in boards)
    remaining = [b.name for b in boards if not (b / "data_not_in_git" / MATCH_PENDING).is_file()]
    if remaining:
        raise RuntimeError(f"Match state changed during reset: {remaining[:5]}")
    print(f"{len(boards)} boards pending a fresh match ({added} newly requested).")


if __name__ == "__main__":
    main()
