<!-- atlas-category:start -->
# I²C · LTR-507ALS Breakout

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0024 · 059356

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_soldered_electronics_digital_light_proximity_sensor_ltr_507_als_breakout_hardware_design_sensor_light_ltr507als_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_proximity/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_digital_light_proximity_sensor_ltr_507_als_breakout_hardware_design_sensor_light_ltr507als_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22 × 38 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | SMD_JUMPER_3_PAD_TRACE | 1 → SCL_PULL5, 3 → SDA_PULL5 | Signal names on the same device | [B2](../../../functional_block_communication_i2c_pullups/example/example_0089/README.md) |
| JP2 | SMD_JUMPER_3_PAD_TRACE | 1 → SCL_PULL3,3, 3 → SDA_PULL3,3 | Signal names on the same device | [B3](../../../functional_block_communication_i2c_pullups/example/example_0090/README.md) |
| K3 | HEADER_MALE_4X1 | 3 → SDA5, 4 → SCL5 | Signal names on the same connector | [B13](../../../functional_block_connector_header/example/example_1314/README.md) |
| U1 | NMOS-DUAL | 3 → SCL5, 6 → SDA5 | Signal names on the same device | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0055/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on LTR-507ALS Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
