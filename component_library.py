"""Locate a read-only OOMP Electronics checkout. Only first use can need Git."""
from pathlib import Path
import subprocess
import tempfile


def available(checkout):
    # Git creates the work tree a file at a time during an initial checkout.
    if (checkout / ".git/index.lock").exists() and not (checkout / ".git/index").exists():
        return False
    parts = checkout / "parts"
    return parts.is_dir() and any(p.is_file() for p in parts.glob("electronic_*/working.yaml"))


def locate(root, config):
    source = (root / config["component_sync_source"]).resolve()
    if source == root.resolve():
        raise ValueError("The project cannot be its own component library")
    if available(source):
        return source
    fallback = root / "component_catalog"
    # Avoid a second download while another client is initializing the sibling.
    git = source / ".git"
    if (not (git / "index").exists() and
            ((git / "index.lock").exists() or any((git / "objects/pack").glob("tmp_pack_*"))) and
            not available(fallback)):
        return source
    return fallback


def ensure(root, config, checkout):
    """Install only into a vacant local fallback. Never update an existing checkout."""
    destination = root / "component_catalog"
    if checkout == destination and (checkout / "manifest.json").is_file() and (
        checkout / "matching_index.json"
    ).is_file() and not (checkout / ".git").exists():
        raise RuntimeError(f"Legacy snapshot in {destination}. Move it aside before cloning the full library.")
    if available(checkout):
        return checkout / "parts"
    if checkout != destination:
        raise FileNotFoundError(f"Component library unavailable at {checkout}. Restart the action when checkout finishes.")
    if destination.is_symlink() or destination.resolve() != destination or (
        destination.exists() and (not destination.is_dir() or any(destination.iterdir()))
    ):
        raise RuntimeError(f"Cannot clone into occupied {destination}. Move it aside or set component_sync_source.")
    print(f"Cloning OOMP Electronics into {destination} ...", flush=True)
    with tempfile.TemporaryDirectory(prefix="component_catalog_stage_", dir=root) as tmp:
        stage = Path(tmp) / "checkout"
        subprocess.run(["git", "clone", "-c", "core.longpaths=true", "--depth", "1", "--",
                        config["component_repository_url"], str(stage)], check=True)
        if not available(stage):
            raise ValueError("Cloned repository lacks parts/electronic_*/working.yaml")
        # Another process may have completed its own first run while Git was working.
        if available(destination):
            return destination / "parts"
        if destination.is_dir():
            destination.rmdir()  # Only succeeds for an empty directory.
        stage.rename(destination)
    return destination / "parts"
