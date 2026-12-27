from itertools import combinations
from random import Random

import pytest

from boards.presentation.pinout.layout.working import LEFT, RIGHT, TOP, BOTTOM, route, crosses


def check(points):
    original = points.copy()
    paths = route(points)
    ends = [p[-1] for p in paths]
    assert points == original
    assert len(ends) == len(points)
    assert all(x in (LEFT,RIGHT) and TOP-.001 <= y <= BOTTOM+.001 for x,y in ends)
    for side in (LEFT,RIGHT):
        positions = sorted(y for x,y in ends if x==side)
        assert all(b-a>=24.99 for a,b in zip(positions,positions[1:]))
    for i,path in enumerate(paths):
        assert path[0]==pytest.approx(points[i])
        for a,b in zip(path,path[1:]):
            dx,dy = abs(a[0]-b[0]),abs(a[1]-b[1])
            assert min(dx,dy)<1e-6 or (abs(dx-dy)<1e-6 and dx<=5.00001)
    for first,second in combinations(paths,2):
        for a,b in zip(first,first[1:]):
            for c,d in zip(second,second[1:]):
                assert not crosses(a,b,c,d)
    return paths


def test_fan_from_tight_double_header():
    points = [(136+8*i,y) for i in range(9) for y in (401,421)]
    assert check(points)==route(points)


def test_crossings_and_shared_pads():
    assert crosses((0,0),(2,2),(0,2),(2,0))
    assert not crosses((0,0),(2,2),(0,0),(2,0))
    check([(134,143)]*4+[(153,223)]*4+[(153,363)]*4)


def test_vertical_header_and_fragmented_contacts():
    random = Random(243)
    for size in range(19):
        check([(333,138+i*12) for i in range(size)])
        check([(random.randint(125,335),random.randint(128,431)) for i in range(size)])


def test_bad_page():
    with pytest.raises(ValueError):
        route([(130,230)]*19)
    with pytest.raises(ValueError):
        route([(LEFT-1,300)])
