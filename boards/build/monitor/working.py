"""One local catalogue build per checkout, with progress and cooperative stop."""
from contextlib import contextmanager
import os

from kicad_agents.work_queue import queue_lock

_active = None


class StopRequested(Exception):
    pass


@contextmanager
def session(root):
    global _active
    folder = root / "data_not_in_git/make_all"
    with queue_lock(folder):
        owner = folder / "worker.pid"
        stop = folder / f"stop-{os.getpid()}"
        stop.unlink(missing_ok=True)
        with (folder / "progress.log").open("w", encoding="utf8", buffering=1) as stream:
            _active = (stream, stop)
            try:
                owner.write_text(str(os.getpid()), encoding="ascii")
                yield
            finally:
                _active = None
                owner.unlink(missing_ok=True)
                stop.unlink(missing_ok=True)


def record(line):
    if _active:
        print(line, file=_active[0], flush=True)


def check_stop():
    if _active and _active[1].is_file():
        raise StopRequested
