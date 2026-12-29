<!-- atlas-category:start -->
# I²C bus pull-up resistor · Jed Parsons LIS3DH

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0101 · 3530cc

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_jedp_lis3_dh_breakout_lis3dh_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_acceleration/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_jedp_lis3_dh_breakout_lis3dh_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 10k | 1 → Net-(JP1-B), 2 → SCL/SPC | Optional via I2C_EN to +3V3. Jumper state unknown | [B4](../../../functional_block_communication_i2c_pullups/example/example_0085/README.md) |
| R3 | 10k | 1 → Net-(JP1-A), 2 → SDA/SDI/SDO | Optional via I2C_EN to +3V3. Jumper state unknown | [B4](../../../functional_block_communication_i2c_pullups/example/example_0085/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
