"""Exercise first use with a real local Git remote and no network."""
import subprocess

import pytest

from component_library import locate, ensure
from action_sync_component_catalog import compile_index, batch_token


def fixture(tmp_path):
    root = tmp_path / "project"
    root.mkdir()
    config = {"component_sync_source": "../electronics", "component_repository_url": "unused"}
    return root, config


def record(source, name="electronic_diode_example"):
    path = source / "parts" / name / "working.yaml"
    path.parent.mkdir(parents=True)
    path.write_text("taxonomy_2: diode\n")
    return path


def test_prefer_sibling_and_refresh_only_project_index(tmp_path):
    root, config = fixture(tmp_path)
    source = tmp_path / "electronics"
    path = record(source)
    record(root / "component_catalog", "electronic_old")
    selected = locate(root, config)
    assert selected == source
    parts = ensure(root, config, selected)
    assert parts == source / "parts"
    target = root / "build/component_catalog/matching_index.json"
    first = compile_index(parts, target)
    assert first["part_ids"] == [path.parent.name]
    stamp = target.stat().st_mtime_ns
    assert compile_index(parts, target) == first
    assert target.stat().st_mtime_ns == stamp
    path.write_text("taxonomy_2: diode\ngeneric_match: {values: [LED]}\n")
    assert compile_index(parts, target)["generic_parts"][0]["rules"]["values"] == ["LED"]
    record(source, "electronic_new")
    path.unlink()
    assert compile_index(parts, target)["part_ids"] == ["electronic_new"]
    assert set(source.iterdir()) == {parts}
    with pytest.raises(ValueError):
        compile_index(parts, source / "matching_index.json")


def test_clone_once_and_preserve_changes(tmp_path):
    root, config = fixture(tmp_path)
    remote = tmp_path / "remote"
    path = record(remote)
    (remote / "README.md").write_text("Full checkout")
    (remote / "parts" / path.parent.name / "model.step").write_bytes(b"model")
    subprocess.run(["git", "init", "-q", str(remote)], check=True)
    subprocess.run(["git", "-C", str(remote), "add", "."], check=True)
    subprocess.run(["git", "-C", str(remote), "-c", "user.name=Test", "-c", "user.email=test@example.org",
                    "commit", "-qm", "fixture"], check=True)
    config["component_repository_url"] = remote.as_uri()
    checkout = locate(root, config)
    assert checkout == root / "component_catalog" and not checkout.exists()
    parts = ensure(root, config, checkout)
    assert (checkout / "README.md").is_file() and (checkout / ".git").is_dir()
    assert (parts / path.parent.name / "model.step").read_bytes() == b"model"
    local = parts / path.parent.name / "working.yaml"
    local.write_text("local changes")
    config["component_repository_url"] = "unused"
    assert ensure(root, config, locate(root, config)) == parts
    assert local.read_text() == "local changes"
    record(tmp_path / "electronics")
    assert locate(root, config) == tmp_path / "electronics"


def test_failed_clone_and_occupied_folder_are_safe(tmp_path):
    root, config = fixture(tmp_path)
    config["component_repository_url"] = str(tmp_path / "missing")
    destination = locate(root, config)
    with pytest.raises(subprocess.CalledProcessError):
        ensure(root, config, destination)
    assert not destination.exists() and not list(root.glob("component_catalog_stage_*"))
    destination.mkdir()
    unrelated = destination / "notes"
    unrelated.write_text("keep")
    with pytest.raises(RuntimeError, match="occupied"):
        ensure(root, config, destination)
    assert unrelated.read_text() == "keep"
    record(destination)
    (destination / "manifest.json").write_text("{}")
    (destination / "matching_index.json").write_text("{}")
    with pytest.raises(RuntimeError, match="Legacy snapshot"):
        ensure(root, config, destination)


def test_in_progress_checkout_does_not_start_second_clone(tmp_path):
    root, config = fixture(tmp_path)
    source = tmp_path / "electronics"
    pack = source / ".git/objects/pack"
    pack.mkdir(parents=True)
    (pack / "tmp_pack_test").touch()
    assert locate(root, config) == source
    with pytest.raises(FileNotFoundError, match="Restart"):
        ensure(root, config, source)
    assert not (root / "component_catalog").exists()


def test_batch_reuses_index_and_detects_switch(tmp_path, monkeypatch):
    import action_sync_component_catalog as catalog
    root, config = fixture(tmp_path)
    record(tmp_path / "electronics")
    parts = ensure(root, config, locate(root, config))
    target = root / "index.json"
    index = compile_index(parts, target)
    monkeypatch.setattr(catalog, "COMPONENT_INDEX", target)
    monkeypatch.setattr(catalog, "ensure_components", lambda: parts)
    monkeypatch.setenv("OOMP_PROJECT_BATCH_INDEX", batch_token(parts, target.read_bytes()))
    monkeypatch.setattr(catalog, "compile_index", lambda *_: pytest.fail("Repeated component scan"))
    assert catalog.matching_index.__wrapped__() == index
    monkeypatch.setattr(catalog, "ensure_components", lambda: root / "other")
    with pytest.raises(RuntimeError, match="checkout or matching index changed"):
        catalog.matching_index.__wrapped__()
