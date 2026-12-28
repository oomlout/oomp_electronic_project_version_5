<!-- atlas-category:start -->
# Address strap · INA219 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0093 · a23334

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_soldered_electronics_voltage_current_sensor_ina219_breakout_hardware_design_sensor_power_ina219_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0209/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_voltage_current_sensor_ina219_breakout_hardware_design_sensor_power_ina219_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | SMD_JUMPER | 1 → A0, 2 → VCC | Address selector candidate. Verify input function and jumper state | [B7](../../../functional_block_configuration_address/example/example_0132/README.md) |
| JP3 | SMD_JUMPER | 1 → A1, 2 → VCC | Address selector candidate. Verify input function and jumper state | [B8](../../../functional_block_configuration_address/example/example_0133/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
