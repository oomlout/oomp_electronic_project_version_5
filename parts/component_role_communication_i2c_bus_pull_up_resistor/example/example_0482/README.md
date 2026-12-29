<!-- atlas-category:start -->
# I²C bus pull-up resistor · mini-motor-controller

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0482 · 8e0110

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_jana_marie_mini_motor_controller_mini_motor_controller_current/README.md) · [Board pattern](../../../board_pattern_drive_stepper/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_jana_marie_mini_motor_controller_mini_motor_controller_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 5k1 | 1 → SCL, 2 → +3V3 | Direct pull-up to +3V3 | [B3](../../../functional_block_connector_i2c_header/example/example_0014/README.md) |
| R2 | 5k1 | 1 → SDA, 2 → +3V3 | Direct pull-up to +3V3 | [B3](../../../functional_block_connector_i2c_header/example/example_0014/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
