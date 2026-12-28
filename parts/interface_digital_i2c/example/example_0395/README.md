<!-- atlas-category:start -->
# I²C · Adafruit CH552 QT Py

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0395 · 5fe10d

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ch552_qt_py_pcb_adafruit_ch552_qt_py_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_usb_c/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ch552_qt_py_pcb_adafruit_ch552_qt_py_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 17.78 × 20.701 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QTSKINNY | 3 → P3.4/SDA, 4 → P3.3/SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_stemma_qt/example/example_0076/README.md) |
| IC1 | CH552PP | 12 → P3.3/SCL, 13 → P3.4/SDA | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_ch552/example/example_0002/README.md) |
| JP1 | HEADER-1X7_CASTEL | 5 → P3.4/SDA, 6 → P3.3/SCL, 5C → P3.4/SDA, 6C → P3.3/SCL | Signal names on the same connector | [B8](../../../functional_block_connector_castellated/example/example_0012/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit CH552 QT Py](summary.svg)](summary.svg)
<!-- atlas-category:end -->
