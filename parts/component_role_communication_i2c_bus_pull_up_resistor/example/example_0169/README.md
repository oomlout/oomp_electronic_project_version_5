<!-- atlas-category:start -->
# I²C bus pull-up resistor · Hall Effect Digital Output easyC

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0169 · 5a36e3

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_soldered_electronics_hall_effect_sensor_breakout_with_digital_output_easy_c_hardware_design_sensor_hall_digital_easyc_current/README.md) · [Board pattern](../../../board_pattern_sensor_magnetic_hall_switch/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_hall_effect_sensor_breakout_with_digital_output_easy_c_hardware_design_sensor_hall_digital_easyc_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10k | 1 → SDA, 2 → 3V3 | Direct pull-up to 3V3 | [B2](../../../functional_block_communication_i2c_pullups/example/example_0093/README.md) |
| R2 | 10k | 1 → SCL, 2 → 3V3 | Direct pull-up to 3V3 | [B2](../../../functional_block_communication_i2c_pullups/example/example_0093/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
