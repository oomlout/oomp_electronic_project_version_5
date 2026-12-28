<!-- atlas-category:start -->
# I²C bus pull-up resistor · Dual Port Logging Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0471 · fb2b56

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_thing_plus_dual_port_logging_shield_dual_port_logging_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_data_logger/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_thing_plus_dual_port_logging_shield_dual_port_logging_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R18 | 2.2k | 1 → Net-(I2C0-Pad1), 2 → SDA | Optional via I2C0 to VCC. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0344/README.md) |
| R19 | 2.2k | 1 → SCL, 2 → Net-(I2C0-Pad3) | Optional via I2C0 to VCC. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0344/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
