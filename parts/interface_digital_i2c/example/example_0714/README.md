<!-- atlas-category:start -->
# I²C · Adafruit Py Portal

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0714 · b20408

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_current/README.md) · [Board pattern](../../../board_pattern_display_controller/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 88.265 × 64.516 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| I2C0 | JST PH 4 | 3 → SDA, 4 → SCL | Signal names on the same connector | [B40](../../../functional_block_connector_i2c/example/example_0009/README.md) |
| U$2 | ATSAMD51J20 | 63 → SDA, 64 → SCL | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atsamd51j20/example/example_0003/README.md) |
| U3 | ADT7410 | 1 → SCL, 2 → SDA | Signal names on the same device | [B8](../../../functional_block_sensor_environmental_adt7410/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Py Portal](summary.svg)](summary.svg)
<!-- atlas-category:end -->
