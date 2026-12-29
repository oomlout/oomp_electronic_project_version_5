<!-- atlas-category:start -->
# I²C · TSL2561 STEMMA

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0642 · a02a5f

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_tsl2561_breakout_board_pcb_tsl2561_stemma_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_ambient_light/example/example_0017/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_tsl2561_breakout_board_pcb_tsl2561_stemma_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| Q3 | 2N7002D | 1 → SCL_3V, 3 → SDA, 4 → SDA_3V, 6 → SCL | Signal names on the same device | [B3](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0010/README.md) |
| R1 | 10K | 4 → SCL_3V, 6 → SCL, 7 → SDA, 8 → SDA_3V | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0196/README.md) |
| U3 | TSL2561 | CLK → SCL_3V, DATA → SDA_3V | Signal names on the same device | [B5](../../../functional_block_sensor_optical_tsl2561/example/example_0004/README.md) |
| X1 | STEMMA_I2C_RASMT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B7](../../../functional_block_connector_i2c/example/example_0008/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on TSL2561 STEMMA](summary.svg)](summary.svg)
<!-- atlas-category:end -->
