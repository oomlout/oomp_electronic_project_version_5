import pytest

from boards.cad.outline.raster.working import outline, perimeter


def test_perimeter_must_enclose_an_area_and_be_unambiguous():
    with pytest.raises(ValueError, match="does not enclose"):
        perimeter({(0,0),(1,0),(2,0)},1)
    with pytest.raises(ValueError, match="Ambiguous"):
        perimeter({(0,0),(1,1)},1)
    ring = {(x,y) for x in range(6) for y in range(6) if x in (0,5) or y in (0,5)}
    with pytest.raises(ValueError, match="Disconnected"):
        perimeter(ring | {(9,9)},1)


def test_eagle_and_kicad_pixels_must_agree(tmp_path):
    brd = tmp_path/"working.brd"
    tiles = [(x,y) for x in range(3) for y in range(3) if (x,y)!=(1,1)]
    brd.write_text("<eagle><board><plain>"+ "".join(
        f'<rectangle x1="{x}" x2="{x+1}" y1="{y}" y2="{y+1}" layer="20"/>'
        for x,y in tiles)+"</plain></board></eagle>")
    def zone(x,y):
        return (f'\n\t(zone\n\t\t(layer "Edge.Cuts")\n\t\t(polygon\n\t\t\t(pts\n'
                f'(xy {x} {y}) (xy {x+1} {y}) (xy {x+1} {y+1}) (xy {x} {y+1})\n'
                '\t\t\t)\n\t\t)\n\t)')
    converted = [zone(10+x,20-y) for x,y in tiles]
    review = dict(tiles=8, pitch_mm=1)
    path = outline(brd,"".join(converted),review)
    assert path[0] == path[-1] == (10,18)
    assert {(13,18),(13,21),(10,21)} <= set(path)
    with pytest.raises(ValueError,match="number"):
        outline(brd,"".join(converted[:-1]),review)
    converted[-1] = zone(11,19)
    with pytest.raises(ValueError,match="differ"):
        outline(brd,"".join(converted),review)
