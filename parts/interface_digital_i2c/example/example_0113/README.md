<!-- atlas-category:start -->
# I²C · Adafruit Hallowing M4

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0113 · 1823f8

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_hallowing_m4_pcb_adafruit_hallowing_m4_current/README.md) · [Board pattern](../../../board_pattern_controller_wearable/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_hallowing_m4_pcb_adafruit_hallowing_m4_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8001 × 60.0968 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| I2C1 | JST PH 4 | 3 → SDA, 4 → SCL | Signal names on the same connector | [B43](../../../functional_block_connector_i2c/example/example_0001/README.md) |
| IC2 | MSA301 | 2 → SDA_3V, 12 → SCL_3V | Signal names on the same device | [B10](../../../functional_block_sensor_motion_msa301/example/example_0002/README.md) |
| MS2 | FEATHERWING_SMTDUALNOHOLES | 17 → SDA_3V, 18 → SCL_3V, 17B → SDA_3V, 18B → SCL_3V | Signal names on the same connector | [B42](../../../functional_block_connector_header_feather/example/example_0004/README.md) |
| Q7 | BSS138 | 1 → SDA_3V, 3 → SCL, 4 → SCL_3V, 6 → SDA | Signal names on the same device | [B7](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0004/README.md) |
| R27 | 10K | 5 → SCL, 6 → SCL_3V, 7 → SDA_3V, 8 → SDA | Signal names on the same device | [B4](../../../functional_block_configuration_resistor_network/example/example_0036/README.md) |
| U$63 | ATSAMD51J19 | 29 → SDA_3V, 30 → SCL_3V | Signal names on the same device | [B8](../../../functional_block_controller_microcontroller_atsamd51j19/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Hallowing M4](summary.svg)](summary.svg)
<!-- atlas-category:end -->
