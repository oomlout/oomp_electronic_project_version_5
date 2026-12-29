<!-- atlas-category:start -->
# I²C · PIR Movement Sensor easyC

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0795 · c34e50

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_soldered_electronics_pir_movement_sensor_board_with_easy_c_hardware_design_sensor_pir_movement_easyc_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_presence/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_pir_movement_sensor_board_with_easy_c_hardware_design_sensor_pir_movement_easyc_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 38 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| K1 | easyC-SMD | 1 → SCL, 2 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_easyc/example/example_0007/README.md) |
| K3 | easyC-SMD | 1 → SCL, 2 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_easyc/example/example_0007/README.md) |
| U3 | ATTINY404-SSNR | 8 → SDA, 9 → SCL | Signal names on the same device | [B3](../../../functional_block_controller_microcontroller_attiny404/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on PIR Movement Sensor easyC](summary.svg)](summary.svg)
<!-- atlas-category:end -->
