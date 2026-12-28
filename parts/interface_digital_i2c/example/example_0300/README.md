<!-- atlas-category:start -->
# I²C · Adafruit Py Portal Titano

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0300 · 48d350

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_titano_current/README.md) · [Board pattern](../../../board_pattern_display_controller/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_py_portal_pcb_adafruit_py_portal_titano_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 91.44 × 65.659 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| I2C0 | JST PH 4 | 3 → SDA, 4 → SCL | Signal names on the same connector | [B39](../../../functional_block_connector_i2c/example/example_0002/README.md) |
| IC3 | ATECCX08 | 5 → SDA_3V, 6 → SCL_3V | Signal names on the same device | [B72](../../../functional_block_security_authentication/example/example_0002/README.md) |
| Q4 | BSS138 | 1 → SDA_3V, 3 → SCL, 4 → SCL_3V, 6 → SDA | Signal names on the same device | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0016/README.md) |
| R13 | 10K | 5 → SCL, 6 → SCL_3V, 7 → SDA_3V, 8 → SDA | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0093/README.md) |
| U$2 | ATSAMD51J20 | 63 → SDA_3V, 64 → SCL_3V | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_atsamd51j20/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Py Portal Titano](summary.svg)](summary.svg)
<!-- atlas-category:end -->
