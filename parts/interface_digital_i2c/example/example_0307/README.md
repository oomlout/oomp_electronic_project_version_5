<!-- atlas-category:start -->
# I²C · BMP388 Breakout

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0307 · 4b1a72

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_soldered_electronics_pressure_temperature_sensor_bmp388_breakout_hardware_design_sensor_pressure_temp_bmp388_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_atmospheric_pressure/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_pressure_temperature_sensor_bmp388_breakout_hardware_design_sensor_pressure_temp_bmp388_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 38 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | SMD_JUMPER_3_PAD_TRACE | 1 → SDA_PULL5, 3 → SCL_PULL5 | Signal names on the same device | [B2](../../../functional_block_communication_i2c_pullups/example/example_0087/README.md) |
| JP3 | SMD_JUMPER_3_PAD_TRACE | 1 → SDA_PULL3.3, 3 → SCL_PULL3.3 | Signal names on the same device | [B3](../../../functional_block_communication_i2c_pullups/example/example_0088/README.md) |
| K2 | HEADER_MALE_4X1 | 1 → SCL5, 2 → SDA5 | Signal names on the same connector | [B13](../../../functional_block_connector_header/example/example_1304/README.md) |
| U2 | NMOS-DUAL | 3 → SCL5, 6 → SDA5 | Signal names on the same device | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0053/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on BMP388 Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
