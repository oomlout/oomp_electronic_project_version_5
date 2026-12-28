import pytest

from boards.build.navigation.working import prune


def test_archive_stale_pages_and_preserve_notes(tmp_path):
    nav = tmp_path / "navigation"
    obsolete = nav / "functional_block/chip/maker/README.md"
    obsolete.parent.mkdir(parents=True)
    obsolete.write_text(
        "<!-- block-examples:start -->\n# Superseded example\n<!-- block-examples:end -->"
    )
    old = nav / "atlas/gaps/017.md"
    old.parent.mkdir(parents=True)
    old.write_text('[All groups](README.md)\n<a id="group-1"></a>')
    notes = nav / "functional_block/notes.md"
    notes.write_text("Manually authored guidance")
    (nav / "README.md").write_text("[Guidance](functional_block/notes.md)")
    archive = tmp_path / "archive"
    removed = prune(nav, archive, {"README.md"})
    assert set(removed) == {
        "functional_block/chip/maker/README.md",
        "atlas/gaps/017.md",
    }
    assert not obsolete.parent.exists()
    assert notes.is_file()
    assert next(archive.glob("*/functional_block/chip/maker/README.md")).is_file()
    assert not prune(nav, archive, {"README.md"})


def test_never_remove_a_linked_or_needed_page(tmp_path):
    nav = tmp_path / "navigation"
    nav.mkdir()
    (nav / "README.md").write_text("[Active](old.md)")
    a = nav / "old.md"
    a.write_text(
        "<!-- catalogue-blocks:start -->\ntitle\n<!-- catalogue-blocks:end -->"
    )
    with pytest.raises(ValueError, match="Broken navigation"):
        prune(nav, tmp_path / "archive", {"README.md"})
    with pytest.raises(ValueError, match="omitted pages"):
        prune(nav, tmp_path / "archive", {"new.md"})
    assert a.exists()
