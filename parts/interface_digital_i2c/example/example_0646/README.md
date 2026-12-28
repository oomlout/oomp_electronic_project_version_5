<!-- atlas-category:start -->
# I²C · INA219 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0646 · a23334

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_soldered_electronics_voltage_current_sensor_ina219_breakout_hardware_design_sensor_power_ina219_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0209/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_voltage_current_sensor_ina219_breakout_hardware_design_sensor_power_ina219_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 38 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| K2 | easyC-SMD | 1 → SCL, 2 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_easyc/example/example_0005/README.md) |
| K3 | HEADER_MALE_4X1 | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_easyc/example/example_0005/README.md) |
| K4 | easyC-SMD | 1 → SCL, 2 → SDA | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_easyc/example/example_0005/README.md) |
| U1 | INA219 | 5 → SCL, 6 → SDA | Signal names on the same device | [B4](../../../functional_block_sensor_current_ina219/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on INA219 Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
