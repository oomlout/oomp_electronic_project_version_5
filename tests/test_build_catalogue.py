import pytest

from boards.build import working as make
from boards.build.catalogue import stages, working
from boards.build.catalogue.diagrams import protect


def fixture(root):
    board = "oomp_project_github_fixture"
    inputs = root / "config/part_details" / board
    inputs.mkdir(parents=True)
    (inputs / "working.yaml").write_text("{}", encoding="utf8")
    queue = root / "report/functional_blocks/harvest/catalogue/reconciliation"
    queue.mkdir(parents=True)
    (queue / "boards.csv").write_text(
        "short,project_id\n000001," + board + "\n", encoding="utf8"
    )
    return board


def test_local_catalogue_is_last_and_runs_once(tmp_path, monkeypatch):
    name = fixture(tmp_path)
    steps = []
    monkeypatch.setattr(
        make, "build", lambda root, key, **options: steps.append(key) or "current"
    )
    monkeypatch.setattr(
        working, "generate_catalogue", lambda root, log: steps.append("final")
    )
    assert make.build_all(tmp_path, assets_only=True) == 0
    assert steps == [name, "final"]
    steps.clear()
    assert make.build_all(tmp_path, catalogue_only=True) == 0
    assert steps == ["final"]


def test_failed_project_cannot_publish_a_fresh_catalogue(tmp_path, monkeypatch):
    fixture(tmp_path)
    monkeypatch.setattr(
        make, "build", lambda *a, **k: (_ for _ in ()).throw(ValueError("drift"))
    )
    monkeypatch.setattr(
        working, "generate_catalogue", lambda *a: pytest.fail("should not publish")
    )
    assert make.build_all(tmp_path, assets_only=True) == 1


def test_coverage_and_manual_artwork(tmp_path):
    fixture(tmp_path)
    assert len(working.inventory(tmp_path)) == 1
    other = tmp_path / "config/part_details/oomp_project_github_extra"
    other.mkdir()
    (other / "working.yaml").touch()
    with pytest.raises(ValueError, match="Reconcile"):
        working.inventory(tmp_path)
    with pytest.raises(ValueError, match="Edited diagram"):
        protect({"a.pdf": "first"}, {"a.pdf": "author edit"})


def test_overview_is_repeatable_and_preserves_surrounding_text(tmp_path):
    p = tmp_path / "README.md"
    p.write_text(
        "intro\n<!-- atlas-overview:start -->old<!-- atlas-overview:end -->\nnotes"
    )
    stages.replace_section(p, "new")
    before = p.stat().st_mtime_ns
    stages.replace_section(p, "new")
    assert p.stat().st_mtime_ns == before
    assert (
        p.read_text()
        == "intro\n<!-- atlas-overview:start -->\nnew\n<!-- atlas-overview:end -->\nnotes"
    )


def test_build_order_and_no_publishers():
    actions = [s for _, s in stages.pipeline(stages.ROOT, []) if isinstance(s, tuple)]
    assert ("boards.board_atlas.working", "survey") in actions
    assert ("boards.board_atlas.working", "verify") in actions
    assert actions.index(("boards.functional_blocks.squares.working",)) < actions.index(
        ("boards.board_atlas.working", "survey")
    )
    assert all(x[0].startswith("boards.") and "package" not in x[0] for x in actions)


def test_pattern_without_electrical_blocks_and_single_board():
    from xml.etree import ElementTree

    from boards.functional_blocks.summary_preview.working import pattern_svg

    empty = pattern_svg("board_pattern_artwork", "Artwork", [{"groups": []}])
    assert "No electrical blocks" in empty
    svg = pattern_svg(
        "board_pattern_test",
        "Test",
        [
            {
                "groups": [
                    {
                        "path": ["functional_block", "connector"],
                        "role": "connector",
                        "name": "Header",
                    }
                ]
            }
        ],
    )
    assert "Header" in svg
    ElementTree.fromstring(svg)
