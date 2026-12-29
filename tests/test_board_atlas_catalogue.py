"""Smoke-test the bundled script without a browser profile, network or server."""
import json
import shutil
import subprocess
import pytest

from boards.board_atlas.files import REPORT


def test_search_and_group_tables_are_reports(tmp_path, monkeypatch):
    from boards.board_atlas import publish
    from boards.board_atlas.categories.pages import NAV, trail
    from action_generate_navigation import _render_navigation_page

    report = tmp_path / "report/board_atlas"
    index = tmp_path / "index.json"
    index.write_text('{"boards":[]}')
    monkeypatch.setattr(publish, "REPORT", report)
    monkeypatch.setattr(publish, "INDEX", index)
    publish.catalogue([])
    assert "catalogue.md" in (report / "index.html").read_text("utf8")
    assert "../../navigation/interface/README.md" in (report / "catalogue.md").read_text("utf8")
    for field in publish.FIELDS:
        assert "../catalogue.md" in (report / field / "README.md").read_text("utf8")
    home = _render_navigation_page({"title": "Navigation", "descendant_part_count": 1})
    assert "atlas/" not in home and "interface/README.md" in home
    crumb = trail(NAV / "interface", "interface", {"interface": {"name": "Interface"}})
    assert crumb.startswith("[Navigation](../README.md)")


@pytest.mark.skipif(not shutil.which("node") or not (REPORT/"index.html").exists(), reason="Requires built atlas and Node")
def test_offline_script():
    html = (REPORT/"index.html").read_text("utf8")
    payload = html.split('id="data">')[1].split("</script>")[0]
    js = html.split("<script>")[1].split("</script>")[0]
    assert len(json.loads(payload)) == len(json.loads((REPORT/"boards.json").read_bytes()))
    stub = """
const assert = require('node:assert/strict');
const elements = {};
function element(){return {value:'',innerHTML:'',append(){},add(){},setAttribute(){},
  reset(){for(const el of Object.values(elements))el.value=''}}}
const document = {getElementById(k){return elements[k] ||= element()},
  createElement(){return element()},addEventListener(k,f){this[k]=f}};
function Option(){}
document.getElementById('data').textContent=JSON.stringify(""" + payload + """);
"""
    tests = """
assert.equal($('cards').innerHTML.split('<article>').length,37);
$('next').onclick(); assert.equal(page,1);
$('search').value='ADXL343'; $('form').oninput();
assert.ok($('cards').innerHTML.includes('ADXL345 STEMMA QT'));
$('manufacturer').value='sparkfun'; $('form').oninput();
assert.ok(!$('cards').innerHTML.includes('ADXL345 STEMMA QT'));
$('pilot').onclick(); assert.equal($('cards').innerHTML.split('<article>').length,6);
document.click({target:{dataset:{id:'0'}}});
assert.ok($('compare').innerHTML.includes('<table>'));
document.click({target:{dataset:{id:'0'}}}); assert.equal($('compare').innerHTML,'');
$('clear').onclick(); assert.equal(pilot,false);
$('interface').value='interface_digital_i2c';
$('connector_standard').value='connector_standard_i2c_qwiic';
$('search').value='BME680'; $('form').oninput();
assert.ok($('cards').innerHTML.includes('connector_standard_i2c_qwiic/README.md'));
assert.ok(!$('cards').innerHTML.includes('adafruit_bme680_pcb'));
$('clear').onclick();
for(const word of ['eink','E Ink','e-paper','epaper']){
  $('search').value=word; $('form').oninput();
  assert.equal($('cards').innerHTML.split('<article>').length-1,15);
}
"""
    subprocess.run(["node", "-"], input=(stub+js+tests).encode(), capture_output=True, check=True)
