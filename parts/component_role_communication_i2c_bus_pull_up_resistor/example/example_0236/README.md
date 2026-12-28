<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun Wireless Joy Stick

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0236 · 7c9cc0

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_wireless_joystick_spark_fun_wireless_joy_stick_current/README.md) · [Board pattern](../../../board_pattern_input_joystick/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_wireless_joystick_spark_fun_wireless_joy_stick_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R10 | 4.7K | 1 → N$3, 2 → SDA | Optional via JP2 to 3.3V. Jumper state unknown | [B5](../../../functional_block_communication_i2c_pullups/example/example_0226/README.md) |
| R11 | 4.7K | 1 → N$2, 2 → SCL | Optional via JP2 to 3.3V. Jumper state unknown | [B5](../../../functional_block_communication_i2c_pullups/example/example_0226/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
