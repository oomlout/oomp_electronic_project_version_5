from boards.ingestion.audit.pinouts.working import check_rows


def test_repeated_contacts_are_checked_by_position_and_multiplicity():
    row = dict(reference="J2",pin="1",name="TMS",net="SIG",
               description="Test",side="front",x=1.25,y=4)
    contacts = [row,dict(row,x=3),row]
    record = dict(cad=dict(pins=contacts),
                  connector_overrides={"J2":dict(pins={"1":dict(name="TMS")})})
    csv_rows = [{k:str(v) for k,v in p.items()} for p in reversed(contacts)]
    assert check_rows(record,csv_rows) == []
    assert check_rows(record,csv_rows[:2])
    assert check_rows(record,[*csv_rows[:2],dict(csv_rows[-1],x="3")])


def test_coherent_csv_and_yaml_can_still_miss_an_authored_reference():
    row = dict(reference="NEO_OUT0",pin="1",name="GND",net="GND",
               description="Ground",side="back",x=4,y=0)
    record = dict(cad=dict(pins=[row]),connector_overrides={
        "NEO_OUT":dict(include=True),
        "NEO_OUT0":dict(pins={"1":dict(description="Ground return"),"2":dict(name="LED")}),
        "X1":dict(include=False)})
    assert check_rows(record,[row]) == [
        "Missing connector NEO_OUT",
        "NEO_OUT0.1 differs in description",
        "Missing pin NEO_OUT0.2"]
    record["connector_overrides"] = {"NEO_OUT0":dict(include=False)}
    assert check_rows(record,[row]) == ["NEO_OUT0 explicitly excluded but present"]
