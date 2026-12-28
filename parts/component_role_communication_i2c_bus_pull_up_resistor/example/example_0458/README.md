<!-- atlas-category:start -->
# I²C bus pull-up resistor · Qwiic Solid State Relay

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0458 · f5e937

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_quad_solid_state_relay_qwiic_solid_state_relay_current/README.md) · [Board pattern](../../../board_pattern_relay_controller_i2c/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_quad_solid_state_relay_qwiic_solid_state_relay_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R14 | 4.7k | 1 → Net-(I2C0-Pad1), 2 → SDA/MOSI | Optional via I2C0 to 3.3V. Jumper state unknown | [B6](../../../functional_block_communication_i2c_pullups/example/example_0117/README.md) |
| R15 | 4.7k | 1 → Net-(I2C0-Pad3), 2 → SCL/SCK | Optional via I2C0 to 3.3V. Jumper state unknown | [B6](../../../functional_block_communication_i2c_pullups/example/example_0117/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
