<!-- atlas-category:start -->
# I²C bus pull-up resistor · Pi Servo p HAT

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0020 · 0a0dcc

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_pi_servo_hat_pi_servo_p_hat_current/README.md) · [Board pattern](../../../board_pattern_driver_servo/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pi_servo_hat_pi_servo_p_hat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 10k | 1 → LV_SCL, 2 → Net-(JP3-Pad3) | Optional via JP3 to 3.3V. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0109/README.md) |
| R5 | 10k | 1 → LV_SDA, 2 → Net-(JP3-Pad1) | Optional via JP3 to 3.3V. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0109/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
