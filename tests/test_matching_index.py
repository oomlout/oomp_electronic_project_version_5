import json

from boards.build.matches.index.working import generate


def test_saved_match_index(tmp_path):
    cases = {"full": (3, 0), "big": (18, 2), "small": (9, 1), "mid": (3, 1),
             "half": (1, 1), "low": (1, 3), "none": (0, 2), "empty": (0, 0), "missing": None}
    prefix = "oomp_project_github_test_"
    for name, counts in cases.items():
        key = prefix + name
        config = tmp_path / "config/part_details" / key
        config.mkdir(parents=True)
        (config / "working.yaml").write_text("{}")
        if counts is None:
            continue
        folder = tmp_path / "parts" / key
        norm = folder / "oomp_normalized"
        (norm / "oomp").mkdir(parents=True)
        (norm / "presentation").mkdir()
        (norm / "oomp/matches.json").write_text("{}")
        (folder / "README.md").write_text("## Component matching\n")
        (norm / "presentation/part_counts.json").write_text(json.dumps({
            "matched_component_count": counts[0],
            "unmatched_physical_component_count": counts[1],
            "non_physical_symbol_count": 100,
        }))
    assert generate(tmp_path)
    path = tmp_path / "report/matching_coverage.md"
    page = path.read_text("utf8")
    assert "35 of 45 eligible references matched" in page
    assert "1 fully matched" in page
    assert page.count("#component-matching)") == 8
    names = ["full", "small", "big", "mid", "half", "low", "none", "empty", "missing"]
    positions = [page.index(prefix + name + "/") for name in names]
    assert sorted(positions) == positions
    assert "## No eligible references" in page and "## Results unavailable" in page
    assert not generate(tmp_path)
