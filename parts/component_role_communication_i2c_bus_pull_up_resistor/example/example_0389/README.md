<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun Qwiic Motor Driver

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0389 · c90630

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_motor_driver_spark_fun_qwiic_motor_driver_current/README.md) · [Board pattern](../../../board_pattern_driver_motor/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_motor_driver_spark_fun_qwiic_motor_driver_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 4.7k | 1 → Net-(JP6-Pad3), 2 → SDA | Optional via JP6 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0308/README.md) |
| R3 | 4.7k | 1 → Net-(JP6-Pad1), 2 → SCL | Optional via JP6 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0308/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
