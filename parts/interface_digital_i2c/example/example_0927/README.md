<!-- atlas-category:start -->
# I²C · Simple Light Sensor easyC

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0927 · e75939

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_soldered_electronics_simple_light_sensor_board_with_easy_c_hardware_design_sensor_light_simple_easyc_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_ambient_light/example/example_0023/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_simple_light_sensor_board_with_easy_c_hardware_design_sensor_light_simple_easyc_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22 × 38 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| K3 | easyC-SMD | 1 → SCL, 2 → SDA | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_easyc/example/example_0006/README.md) |
| K5 | easyC-SMD | 1 → SCL, 2 → SDA | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_easyc/example/example_0006/README.md) |
| U1 | ATTINY404-SSNR | 8 → SDA, 9 → SCL | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_attiny404/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Simple Light Sensor easyC](summary.svg)](summary.svg)
<!-- atlas-category:end -->
