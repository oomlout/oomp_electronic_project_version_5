<!-- atlas-category:start -->
# I²C bus pull-up resistor · Qwiic MLX90393 Magnetometer

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0118 · 408fd1

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_magnetometer_mlx90393_qwiic_mlx90393_magnetometer_current/README.md) · [Board pattern](../../../board_pattern_sensor_magnetic_field/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_magnetometer_mlx90393_qwiic_mlx90393_magnetometer_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10k | 1 → SCL, 2 → Net-(R1-Pad2) | Optional via SJ2 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0160/README.md) |
| R2 | 10k | 1 → SDA, 2 → Net-(R2-Pad2) | Optional via SJ2 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0160/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
