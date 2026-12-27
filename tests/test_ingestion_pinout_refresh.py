import pytest
from boards.ingestion.pinout_refresh.working import VERSION, check_stage, eligible


def test_snapshot_excludes_acquired_but_unfinished_and_changed_revision(tmp_path):
    prior, ready, live, stale = ["oomp_project_github_"+n for n in ("prior", "ready", "live", "stale")]
    for key in (prior, ready, live, stale):
        path = tmp_path / key / "oomp_normalized/presentation/images/pinout.pdf"
        path.parent.mkdir(parents=True)
        path.touch()
    acquired = {ready: "one", live: "two", stale: "three"}
    assert list(eligible(tmp_path, acquired, {ready: "one", stale: "old"})) == [prior, ready]


def package(tmp_path, *, version=VERSION, stale_book=False):
    pdf = pytest.importorskip("pymupdf")
    image = pytest.importorskip("PIL.Image")
    media = tmp_path / "media"
    stage = tmp_path / "stage"
    media.mkdir()
    (stage/"images").mkdir(parents=True)
    (stage/"previews").mkdir()
    for folder in (media, stage):
        for name in ("pinout.csv","bom.csv"):
            (folder/name).write_text("reference,pin\nJ1,1\nJ1,2\n")
    with pdf.open() as book, pdf.open() as pins:
        for _ in range(3):  # Overview and two drill pages
            book.new_page(width=842, height=595)
        for i in range(2):
            pins.new_page(width=842,height=595).insert_text((22,33),f"Connector guide {i}")
        pins.set_metadata({"keywords":version})
        pins.save(stage/"images/pinout.pdf")
        book.insert_pdf(pins)
        if stale_book:
            book[-1].insert_text((22,55),"old label")
        book.save(stage/"contact_sheet.pdf")
    preview = image.new("RGB",(180,150),"white")
    preview.paste("black",(10,10,140,100))
    for name in ("images/pinout.png","previews/pinout.webp","survey.png","previews/survey.webp"):
        preview.save(stage/name)
    return media,stage


def test_multipage_pinout_and_ordered_tables(tmp_path):
    media,stage = package(tmp_path)
    assert check_stage(media,stage,19,18) == 2
    with pytest.raises(ValueError,match="number"):
        check_stage(media,stage,18,18)
    (stage/"pinout.csv").write_text("reference,pin\nJ1,2\nJ1,1\n")
    with pytest.raises(ValueError,match="Changed table"):
        check_stage(media,stage,19,18)


@pytest.mark.parametrize(("change","error"), [
    ({"version":"previous"},"version"), ({"stale_book":True},"Combined PDF")
])
def test_reject_stale_pages(tmp_path,change,error):
    with pytest.raises(ValueError,match=error):
        check_stage(*package(tmp_path,**change),19,18)
