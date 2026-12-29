<!-- atlas-category:start -->
# I²C · MQ138 Breakout easyC

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0318 · 4cec37

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_soldered_electronics_benzene_toluene_acetone_formaldehyde_sensor_mq138_breakout_with_easy_c_hardware_design_sensor_gas_mq138_easyc_current/README.md) · [Board pattern](../../../board_pattern_sensor_gas_volatile_organic_compounds/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_benzene_toluene_acetone_formaldehyde_sensor_mq138_breakout_with_easy_c_hardware_design_sensor_gas_mq138_easyc_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22 × 54 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | SMD_JUMPER_3_PAD_TRACE | 1 → SCL_PULL5, 3 → SDA_PULL5 | Signal names on the same device | [B2](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0056/README.md) |
| JP2 | SMD_JUMPER_3_PAD_TRACE | 1 → SCL_PULL3,3, 3 → SDA_PULL3,3 | Signal names on the same device | [B2](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0056/README.md) |
| K1 | easyC-SMD | 1 → SCL, 2 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_easyc/example/example_0006/README.md) |
| K3 | easyC-SMD | 1 → SCL, 2 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_easyc/example/example_0006/README.md) |
| U2 | NMOS-DUAL | 1 → SDA, 3 → SCL5, 4 → SCL, 6 → SDA5 | Signal names on the same device | [B2](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0056/README.md) |
| U4 | ATTINY404-SSNR | 8 → SDA5, 9 → SCL5 | Signal names on the same device | [B3](../../../functional_block_controller_microcontroller_avr_attiny404/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on MQ138 Breakout easyC](summary.svg)](summary.svg)
<!-- atlas-category:end -->
