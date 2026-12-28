"""Smoke-test the bundled script without a browser profile, network or server."""
import json
import shutil
import subprocess
import pytest

from boards.board_atlas.files import NAV, REPORT


@pytest.mark.skipif(not shutil.which("node") or not (NAV/"index.html").exists(), reason="Requires built atlas and Node")
def test_offline_script():
    html = (NAV/"index.html").read_text("utf8")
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
"""
    subprocess.run(["node", "-"], input=(stub+js+tests).encode(), capture_output=True, check=True)
