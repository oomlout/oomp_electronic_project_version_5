<!-- atlas-category:start -->
# I²C bus pull-up resistor · AK9753 Human Movement Sensor

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0456 · f4dc2d

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_human_presence_sensor_breakout_ak9753_ak9753_human_movement_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_infrared_presence/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_human_presence_sensor_breakout_ak9753_ak9753_human_movement_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 4.7k | 1 → SCL, 2 → Net-(JP7-Pad3) | Optional via JP7 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0335/README.md) |
| R5 | 4.7k | 1 → SDA, 2 → Net-(JP7-Pad1) | Optional via JP7 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0335/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
