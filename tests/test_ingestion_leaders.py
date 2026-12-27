import pytest

from boards.ingestion.audit.leaders.working import published_since, timestamp, verify_segments, verify_traces


def test_live_build_scope_uses_start_and_last_event():
    before = "2026-12-26T10:23:23Z"
    start = "2026-12-26T11:23:24+01:00"
    rows = [dict(id="old",status="building",time=before)]
    rows.extend(dict(id=k,status="building",time=start) for k in ["ok","retry","error","live"])
    rows.extend(dict(id=k,status="assets_checked") for k in ["old","ok","retry","error"])
    rows.extend([dict(id="retry",status="building",time=start),dict(id="error",status="error")])
    assert published_since(rows,timestamp("2026-12-26T10:23:24Z")) == ["ok"]
    with pytest.raises(ValueError,match="offset"):
        timestamp("2026-12-26T10:23:24")


def test_pdf_routes_allow_only_short_bevels_and_straight_runs():
    verify_traces([[(165,225),(160,220),(160,205),(155,200),(105,200)]],[(165,225)])
    for jog in [(147,207),(145,203)]:
        with pytest.raises(ValueError,match="bevel"):
            verify_traces([[(160,220),jog,(105,jog[1])]],[(160,220)])


def test_pdf_routes_detect_crossing_on_middle_run():
    paths = [[(220,200),(180,200),(180,280),(105,280)],[(240,235),(105,235)]]
    with pytest.raises(ValueError,match="Crossed"):
        verify_traces(paths,[(220,200),(240,235)])


def test_coincident_surface_pads_keep_separate_labels():
    points = [(200,250)]*2
    verify_segments([(points[0],(113,250)),(points[1],(348,250))],points)


def test_crossing_order():
    points = [(200,150),(200,200)]
    with pytest.raises(ValueError,match="Crossed"):
        verify_segments([(points[0],(113,200)),(points[1],(113,150))],points)
    verify_segments([(points[0],(113,150)),(points[1],(113,200))],points)


def test_incorrect_or_missing_leader():
    with pytest.raises(ValueError,match="away"):
        verify_segments([((135,200),(113,200))],[(136,200)])
    with pytest.raises(ValueError,match="misses"):
        verify_segments([((135,200),(114,200))],[(135,200)])
    with pytest.raises(ValueError,match="leaders for"):
        verify_segments([],[(135,200)])
    with pytest.raises(ValueError,match="overlap"):
        verify_segments([((135,180),(113,180)),((135,200),(113,200))],[(135,180),(135,200)])
