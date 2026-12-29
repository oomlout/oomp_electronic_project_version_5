"""Discover and launch isolated PCB studio renders from published board inputs."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import hashlib
import json
import logging
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[3]
BASE = Path("C:/oomp_board_render")
PCB = "original_converted/working.kicad_pcb"
MATCHES = "oomp/matches.json"
IMAGE = "presentation/images/pcb_studio.png"
STUDIO = ROOT / "styles/blender_studio.json"
DEVICES = ("AUTO", "OPTIX", "CUDA", "HIP", "ONEAPI", "METAL", "CPU")
log = logging.getLogger("render_run")


def board_path(key):
    if not re.fullmatch(r"oomp_project_[a-z0-9_]+", key):
        raise ValueError(f"Invalid board ID {key!r}")
    board = ROOT / "parts" / key / "oomp_normalized"
    target = board / IMAGE
    if target.resolve() != target or target.is_symlink():
        raise ValueError(f"Refusing redirected render path {target}")
    return board


def check_png(path, size=None):
    from PIL import Image

    with Image.open(path, formats=["PNG"]) as image:
        if size and image.size != size:
            raise ValueError(f"Wrong render dimensions {image.size}, expected {size}")
        image.verify()
    with Image.open(path, formats=["PNG"]) as image:
        image.load()


def inspect_board(key, force):
    from kicad_agents.oomp_assembly import file_hash

    board = board_path(key)
    target = board / IMAGE
    previous = None
    reason = "missing"
    if target.exists():
        try:
            check_png(target)
        except (OSError, SyntaxError, ValueError) as exc:
            reason = f"invalid PNG ({exc})"
        else:
            if not force:
                return None
            reason = "forced"
        previous = file_hash(target)

    pcb, report = board / PCB, board / MATCHES
    missing = [str(p.name) for p in (pcb, report) if not p.is_file() or not p.stat().st_size]
    if missing:
        raise ValueError("Missing or empty " + ", ".join(missing))
    pcb_hash = file_hash(pcb)
    payload = report.read_bytes()
    matches = json.loads(payload)
    if not isinstance(matches.get("references"), dict):
        raise ValueError("Missing match references")
    if matches.get("pcb_sha256") != pcb_hash:
        raise ValueError("Saved matches lack a matching PCB hash")
    return dict(id=key, reason=reason, previous=previous, pcb=pcb_hash,
                matches=hashlib.sha256(payload).hexdigest())


def discover(args):
    keys = sorted({p.name for base in ("parts", "config/part_details")
                   for p in (ROOT / base).glob("oomp_project_*") if p.is_dir()})
    if args.board:
        if args.board not in keys:
            raise ValueError(f"Unknown board ID {args.board}")
        keys = [args.board]
    if not keys:
        raise ValueError("No board folders discovered")
    jobs, blocked = [], []
    verified = 0
    # Overlap file reads on shares, retaining the same order on every PC.
    with ThreadPoolExecutor(max_workers=4) as pool:
        scans = {key: pool.submit(inspect_board, key, args.force) for key in keys}
        for index, (key, scan) in enumerate(scans.items(), 1):
            if index % 200 == 0:
                log.info("Checking board %d of %d", index, len(keys))
            try:
                job = scan.result()
            except Exception as exc:
                log.warning("Blocked %s | %s", key, exc)
                blocked.append(dict(id=key, error=str(exc)))
                continue
            if job is None:
                verified += 1
            else:
                jobs.append(job)
    selected = jobs[:args.limit]
    log.info("%d boards | %d verified | %d need rendering | %d blocked | %d selected",
             len(keys), verified, len(jobs), len(blocked), len(selected))
    if args.dry_run:
        for job in selected:
            log.info("%s | %s", job["id"], job["reason"])
    return dict(repository=str(ROOT), device=args.device, verified=verified, blocked=blocked,
                needed=len(jobs), jobs=selected)


def write_worker(folder):
    # The batch contains no board names or user-supplied command fragments.
    python = sys.executable.replace("%", "%%")
    repo = str(ROOT).replace("%", "%%")
    batch = (
        '@echo off\nsetlocal\ncd /d "%~dp0" || exit /b 1\n'
        f'set "PYTHONPATH={repo}"\n'
        'set "PYTHONDONTWRITEBYTECODE=1"\n'
        f'"{python}" -B -u -X utf8 -m boards.build.render_run.working --worker\n'
        'exit /b %errorlevel%\n'
    )
    (folder / "worker.bat").write_text(batch, encoding="mbcs", newline="\r\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", "--list", action="store_true", help="Preview the queue without rendering")
    parser.add_argument("--limit", type=int, help="Select at most N ready boards")
    parser.add_argument("--board", help="Exact parts folder ID")
    parser.add_argument("--force", action="store_true", help="Also replace verified images")
    parser.add_argument("--device", type=str.upper, choices=DEVICES, default="AUTO",
                        help="Cycles backend. AUTO requires a GPU. CPU is opt-in.")
    parser.add_argument("--worker", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be positive")
    if os.name != "nt" or BASE.resolve() != BASE or BASE.is_relative_to(ROOT):
        parser.error("Requires a dedicated C:\\oomp_board_render directory outside the Windows checkout")
    if args.worker:
        folder = Path.cwd().resolve()
        if folder.parent != BASE or not (folder / "queue.json").is_file():
            parser.error("Run the generated worker from its own run directory")
    else:
        BASE.mkdir(exist_ok=True)
        folder = Path(tempfile.mkdtemp(prefix=datetime.now().strftime("run-%Y%m%d-%H%M%S-"), dir=BASE))
    os.chdir(folder)
    os.environ.update(TEMP=str(folder), TMP=str(folder), TMPDIR=str(folder))
    tempfile.tempdir = str(folder)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s",
                        handlers=[logging.StreamHandler(sys.stdout),
                                  logging.FileHandler(folder / "run.log", encoding="utf-8")])
    try:
        log.info("Run directory %s", folder)
        from PIL import Image  # noqa: F401 - fail once before scanning if Pillow is missing
        from . import worker
        queue = folder / "queue.json"
        if args.worker:
            return worker.run(folder, json.loads(queue.read_bytes()))
        log.info("Scanning published board files...")
        plan = discover(args)
        queue.write_text(json.dumps(plan, indent=2), encoding="utf-8")
        if args.dry_run and plan["jobs"]:
            worker.check_tools()
        if args.dry_run or not plan["jobs"]:
            return int(bool(plan["blocked"]))
        write_worker(folder)
        return subprocess.run([os.environ["COMSPEC"], "/d", "/c", "worker.bat"], cwd=folder).returncode
    except ImportError as exc:
        log.error("%s. Use Python 3.12 with PyYAML and Pillow installed.", exc)
    except (FileNotFoundError, ValueError, RuntimeError) as exc:
        log.error("%s", exc)
    except Exception:
        log.exception("Render run failed")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
