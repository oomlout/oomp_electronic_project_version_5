<!-- atlas-category:start -->
# I²C · Adafruit Py Portal Pynt

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0627 · 9c8c5a

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_pynt_current/README.md) · [Board pattern](../../../board_pattern_display_controller/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_pynt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 66.802 × 53.213 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| I2C0 | JST PH 4 | 3 → SDA, 4 → SCL | Signal names on the same connector | [B32](../../../functional_block_connector_i2c/example/example_0007/README.md) |
| IC3 | ATECCX08 | 5 → SDA_3V, 6 → SCL_3V | Signal names on the same device | [B58](../../../functional_block_security_authentication/example/example_0003/README.md) |
| Q4 | BSS138 | 1 → SDA_3V, 3 → SCL, 4 → SCL_3V, 6 → SDA | Signal names on the same device | [B5](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0036/README.md) |
| R4 | 10K | 5 → SCL, 6 → SCL_3V, 7 → SDA_3V, 8 → SDA | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0187/README.md) |
| U$2 | ATSAMD51J20 | 63 → SDA_3V, 64 → SCL_3V | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_atsamd51j20/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Py Portal Pynt](summary.svg)](summary.svg)
<!-- atlas-category:end -->
