import yaml
import pytest
import action_generate

import working_oomp_populate_project as projects


def test_held_and_backup_pcb_never_enter_populate(tmp_path):
    raw = tmp_path / "harvested" / "shop"
    raw.mkdir(parents=True)
    (raw / "1.yaml").write_text("pcb_match: {status: review}\nprevious_project: {}")
    product = dict(provider="shop", product_id="2", title="Sensor", product_url="https://shop/2", board_type="sensor",
                   project=dict(github_user="shop", github_repository="Family",
                                version=dict(git_ref="main", source_format="eagle", project_file_path="Backups/Board")))
    (raw / "2.yaml").write_text(yaml.safe_dump(product))
    options = []
    projects.main(options=options, data_directory=tmp_path)
    assert options == []


def test_raw_products_join_curated_board_and_keep_distinct_board(tmp_path):
    owner = tmp_path / "vendor"
    owner.mkdir()
    (owner / "working.yaml").write_text("""
github_user: Vendor
projects:
- github_repository: Family
  versions:
  - board: curated_a
    git_ref: master
    project_file_path: Hardware/A
    review_notes: [Retain this decision]
""", encoding="utf-8")
    directory = tmp_path / "harvested" / "shop"
    directory.mkdir(parents=True)
    for code, stem in (("01", "A"), ("02", "A"), ("03", "B")):
        version = dict(board=stem, project_file_path="Hardware/" + stem, git_ref="main", source_format="kicad")
        record = dict(provider="shop", product_id=code, title=stem, product_url="https://example.org/" + code,
                      board_type="sensor", project=dict(github_user="vendor", github_repository="Family", version=version))
        (directory / (code + ".yaml")).write_text(yaml.safe_dump(record), encoding="utf-8")
    options = []
    projects.main(options=options, data_directory=tmp_path)
    first, second = options
    assert first["project_board"] == "curated_a"
    assert first["project_git_ref"] == "master"
    assert first["project_review_notes"] == ["Retain this decision"]
    assert [product["product_id"] for product in first["project_products"]] == ["01", "02"]
    assert second["project_file_path"] == "Hardware/B"
    assert second["project_products"][0]["product_id"] == "03"


def test_existing_ids_inventory_and_vendor_provenance_survive_replay(tmp_path, monkeypatch):
    """A historical ID, an inventoried PCB, and a new sibling in the same repo."""
    data = tmp_path / "config"
    raw = data / "harvested/shop"
    raw.mkdir(parents=True)
    inventory = tmp_path / "report/adafruit_sparkfun_pcb_projects_last_updated.yaml"
    inventory.parent.mkdir()
    inventory.write_text("repositories: [{organization: Vendor, name: Family, status: TODO, pcb_sources: [HW/B.brd]}]")
    identifier = "oomp_project_github_vendor_family_old_name_current"
    saved = tmp_path / "parts" / identifier / "working.yaml"
    saved.parent.mkdir(parents=True)
    existing = dict(project_github_user="vendor", project_github_repository="Family",
                    project_file_path="HW/A", project_version="current", project_git_ref="main")
    for number, value in enumerate(identifier.split("_")[:5] + ["old_name", "current"], 1):
        existing[f"taxonomy_{number}"] = value
    saved.write_text(yaml.safe_dump(existing))
    for code, stem in (("1", "A"), ("2", "B"), ("3", "C")):
        product = dict(provider="shop", product_id=code, title="Board " + stem,
                       product_url="https://shop.example/products/" + code, board_type="sensor",
                       project=dict(github_user="Vendor", github_repository="Family", version=dict(
                           project_file_path="HW/" + stem, board="new_name_" + stem, git_ref="main", source_format="eagle")))
        (raw / (code + ".yaml")).write_text(yaml.safe_dump(product))
    (raw / "copy.yaml").write_bytes((raw / "1.yaml").read_bytes())
    monkeypatch.setattr(action_generate, "ROOT", tmp_path)
    monkeypatch.setattr(action_generate, "PROJECT_PARTS", tmp_path / "parts")
    monkeypatch.setattr(projects, "PROJECT_DATA_DIRECTORY", data)
    expected = {identifier, "oomp_project_github_vendor_family_new_name_c_current"}
    for _ in range(2):
        assert {path.name for path in action_generate.populate()} == expected
        for folder in ("parts", "parts_source"):
            record = yaml.safe_load((tmp_path / folder / identifier / "working.yaml").read_bytes())
            assert [(item["product_id"], item["product_url"]) for item in record["project_products"]] == [
                ("1", "https://shop.example/products/1")]
    conflict = yaml.safe_load((raw / "1.yaml").read_bytes())
    conflict["project"]["version"]["project_file_path"] = "HW/D"
    (raw / "copy.yaml").write_text(yaml.safe_dump(conflict))
    with pytest.raises(ValueError, match="another indexed PCB|conflicting PCB"):
        action_generate.populate()
