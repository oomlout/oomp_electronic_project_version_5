<!-- atlas-category:start -->
# I²C · CCS811

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0187 · 2b98c6

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ccs811_breakout_pcb_ccs811_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_air_quality/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ccs811_breakout_pcb_ccs811_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 20.32 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP3 | HEADER-1X870MIL | 4 → SDA, 5 → SCL | Signal names on the same connector | [B9](../../../functional_block_connector_header/example/example_0227/README.md) |
| Q3 | 2N7002D | 1 → SCL_3V, 3 → SDA, 4 → SDA_3V, 6 → SCL | Signal names on the same device | [B3](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0010/README.md) |
| R1 | 10k | 5 → SCL_3V, 6 → SDA_3V, 7 → SDA, 8 → SCL | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0060/README.md) |
| U3 | CCS811 | 9 → SDA_3V, 10 → SCL_3V | Signal names on the same device | [B5](../../../functional_block_sensor_environmental_ccs811/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on CCS811](summary.svg)](summary.svg)
<!-- atlas-category:end -->
