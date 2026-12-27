import pytest

from boards.definitions.working import read
from boards.ingestion.products import working as products
from boards.ingestion.products.review.working import decision, install

DATA = dict(project_github_user="adafruit", project_review_notes=["preserved"])
TEXT = "Products https://adafruit.com/product/4438 and https://adafruit.com/product/6573"


def test_review_requires_vendor_link_and_preserves_existing_product(monkeypatch):
    monkeypatch.setattr(products, "harvest", lambda: {})
    monkeypatch.setattr("boards.ingestion.products.review.working.harvest", lambda: {})
    accepted = decision(DATA, TEXT, "4438", "DSOX", "PCB identifies DSOX")
    assert accepted["project_review_notes"][0] == "preserved"
    assert accepted["project_products"][0]["product_url"] == "https://www.adafruit.com/product/4438"
    for record, text in ((DATA, TEXT.replace("4438", "44381")), (dict(DATA, **accepted), TEXT),
                         (DATA, TEXT.replace("adafruit.com","other.adafruit.com"))):
        with pytest.raises(ValueError):
            decision(record, text, "4438", "DSOX", "PCB identifies DSOX")


def test_missing_family_needs_explicit_board_specific_review(monkeypatch):
    data = dict(DATA, project_github_repository="Sensor", project_file_path="Board",
                project_git_ref="main", project_source_format="eagle")
    previous = dict(github_user="adafruit", github_repository="Sensor",
                    version=dict(project_file_path="Board", git_ref="main", source_format="eagle"))
    reason = "Board family is missing from the source"
    candidate = dict(reason=reason, repository="adafruit/sensor", git_ref="main", path="Board.brd")
    finding = dict(status="review", reason=reason, candidates=[candidate])
    sku = dict(provider="adafruit", product_id="4438", title="DSOX", board_type="development",
               product_url="https://www.adafruit.com/product/4438", previous_project=previous,
               pcb_match=finding)
    saved = [sku]
    monkeypatch.setattr(products, "harvest", lambda: {("adafruit","4438"):saved})
    monkeypatch.setattr("boards.ingestion.products.review.working.harvest", products.harvest)
    text = TEXT.split(" and ")[0]
    args = ("4438", "DSOX", "U1 identifies the sensor")
    assert products.evidence(data, text, 1)[0] == []
    with pytest.raises(ValueError):
        decision(data, text, *args)
    reviewed = decision(data, text, *args, confirm_candidate=True)
    assert "board_type" not in reviewed["project_products"][0]
    assert reviewed["project_products"][0]["product_id"] == "4438"
    assert sku["pcb_match"]["status"] == "review"
    for rec, links in [(data,TEXT), (dict(data,project_git_ref="dev"),text),
                       (dict(data,project_file_path="Other"),text),
                       (dict(data,project_source_format="kicad"),text)]:
        with pytest.raises(ValueError):
            decision(rec, links, *args, confirm_candidate=True)
    for bad in (dict(finding, reason="conflicting family"),dict(finding,status="rejected"),
                dict(finding,candidates=[candidate,candidate])):
        saved[0] = dict(sku,pcb_match=bad)
        with pytest.raises(ValueError):
            decision(data, text, *args, confirm_candidate=True)


def test_review_retains_cad_and_rolls_back_validation_failures(tmp_path):
    paths = [tmp_path/str(i)/"working.yaml" for i in range(3)]
    cad = b"# BEGIN generated CAD (test)\ncad: 1\n# END generated CAD\n"
    original = b"# board\nid: test\n" + cad
    for path in paths:
        path.parent.mkdir()
        path.write_bytes(original)
    changes = dict(project_products=[dict(product_id="4438")])
    with pytest.raises(ValueError,match="Recheck failed"):
        install(paths,changes,lambda:False)
    assert all(p.read_bytes()==original for p in paths)
    install(paths,changes,lambda:True)
    for path in paths:
        assert path.read_bytes().endswith(cad)
        assert path.read_bytes().startswith(b"# board")
        assert read(path) == dict(id="test",**changes)
