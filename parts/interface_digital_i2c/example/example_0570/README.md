<!-- atlas-category:start -->
# I²C · Adafruit Py Badge

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0570 · 8dc4e5

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_py_badge_pcb_adafruit_py_badge_current/README.md) · [Board pattern](../../../board_pattern_controller_wearable/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_py_badge_pcb_adafruit_py_badge_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 85.7263 × 54.102 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| I2C0 | JST PH 4 | 3 → SDA, 4 → SCL | Signal names on the same connector | [B46](../../../functional_block_connector_i2c/example/example_0006/README.md) |
| IC4 | LIS3DH | 4 → SCL_3V, 6 → SDA_3V | Signal names on the same device | [B11](../../../functional_block_sensor_motion_lis3dh/example/example_0008/README.md) |
| MS1 | FEATHERWING_SMTDUALNOHOLES | 17 → SDA_3V, 18 → SCL_3V, 17B → SDA_3V, 18B → SCL_3V | Signal names on the same connector | [B44](../../../functional_block_connector_header_feather/example/example_0013/README.md) |
| Q4 | BSS138 | 1 → SDA_3V, 3 → SCL, 4 → SCL_3V, 6 → SDA | Signal names on the same device | [B7](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0033/README.md) |
| R4 | 10K | 5 → SCL, 6 → SCL_3V, 7 → SDA_3V, 8 → SDA | Signal names on the same device | [B4](../../../functional_block_configuration_resistor_network/example/example_0168/README.md) |
| U$24 | ATSAMD51J19 | 29 → SDA_3V, 30 → SCL_3V | Signal names on the same device | [B8](../../../functional_block_controller_microcontroller_atsamd51j19/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Py Badge](summary.svg)](summary.svg)
<!-- atlas-category:end -->
