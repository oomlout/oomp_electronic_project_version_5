<!-- atlas-category:start -->
# I²C bus pull-up resistor · Zio Ultrasonic Distance Sensor

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0042 · 15a576

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_zio_qwiic_ultrasonic_distance_sensor_zio_ultrasonic_distance_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0029/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_zio_qwiic_ultrasonic_distance_sensor_zio_ultrasonic_distance_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R22 | 4.7K ±1% | 1 → SDA, 2 → N$19 | Optional via JP2 to +3V3. Jumper state unknown | [B10](../../../functional_block_communication_i2c_pullups/example/example_0116/README.md) |
| R23 | 4.7K ±1% | 1 → SCL, 2 → N$20 | Optional via JP2 to +3V3. Jumper state unknown | [B10](../../../functional_block_communication_i2c_pullups/example/example_0116/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
