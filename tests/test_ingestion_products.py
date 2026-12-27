from boards.ingestion.products import working

DATA = dict(project_github_user="adafruit", project_github_repository="Widget",
            project_file_path="Hardware/Widget", project_git_ref="main",project_source_format="eagle")
TEXT = """## Widget board PCB
<a href="https://www.adafruit.com/products/42"><img src="assets/image.jpg"><br/>
Click here to purchase one from the Adafruit shop</a>"""


def test_requires_first_party_purchase_evidence(monkeypatch):
    monkeypatch.setattr(working,"harvest",lambda:{})
    links, _, _ = working.evidence(DATA, TEXT, 1)
    assert working.evidence(DATA, TEXT.replace("Widget board",'2.13" eInk Bonnet'), 1)[0][0]["title"]=='2.13" eInk Bonnet'
    assert links == [{"provider":"adafruit","product_id":"42","title":"Widget board",
                      "product_url":"https://www.adafruit.com/product/42"}]
    for text, count in [(TEXT,2), (TEXT + "\nhttps://adafruit.com/product/43",1),
                        (TEXT.replace("Click here","See link"),1),
                        (TEXT.replace("www.adafruit","fake.adafruit"),1)]:
        assert not working.evidence(DATA, text, count)[0]
    spark = "SparkFun Test\n[*SparkFun Test (PRT-01234)*](https://www.sparkfun.com/products/1234)"
    data = dict(DATA,project_github_user="sparkfun")
    assert working.evidence(data,spark,1)[0][0]["product_id"] == "1234"
    assert not working.evidence(data,spark.replace("01234","5678"),1)[0]


def test_harvest_must_match_board_path(monkeypatch):
    saved = dict(provider="adafruit", product_id="42",title="Widget", product_url="https://adafruit.com/product/42",
                 board_type="sensor",pcb_match={"status":"accepted"},
                 project=dict(github_user="adafruit",github_repository="Widget",
                              version=dict(project_file_path="Other",source_format="eagle",git_ref="main")))
    monkeypatch.setattr(working,"harvest",lambda:{("adafruit","42"):[saved]})
    assert not working.evidence(DATA,TEXT,1)[0]
    saved["project"]["version"]["project_file_path"] = "Hardware/Widget"
    assert working.evidence(DATA,TEXT,2)[0][0]["board_type"] == "sensor"


def test_sparkfun_caption_in_image_link_and_panel_exclusion(monkeypatch):
    monkeypatch.setattr(working,"harvest",lambda:{})
    data = dict(DATA,project_github_user="sparkfun")
    text = ("PicoBuck LED Driver\n====\n[![PicoBuck](https://cdn.sparkfun.com/assets/11850-01.jpg)  \n"
            "*PicoBuck LED Driver (COM-11850)*](https://www.sparkfun.com/products/11850)")
    packet = dict(board_file_count=2, selected_boards=[{}],excluded_boards=[dict(auxiliary_words=["panel"])])
    assert working.evidence(data,text,working.design_count(packet))[0][0]["product_id"]=="11850"
    assert working.evidence(data,text.replace(" (COM-11850)",""),1)[0]
    for changed in (text.replace("11850-01","11900-01"), text.replace("COM-11850","COM-09333")):
        assert not working.evidence(data,changed,1)[0]
    packet["excluded_boards"] = [dict(auxiliary_words=[])]
    assert working.design_count(packet)==2
