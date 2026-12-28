<!-- atlas-category:start -->
# I²C bus pull-up resistor · Serial Controlled Motor Driver

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0369 · c0ff5d

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_serial_controlled_motor_driver_serial_controlled_motor_driver_current/README.md) · [Board pattern](../../../board_pattern_driver_motor/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_serial_controlled_motor_driver_serial_controlled_motor_driver_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 4.7k | 1 → Net-(JP7-Pad1), 2 → SDA_OUT | Optional via JP7 to VCC. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0294/README.md) |
| R5 | 4.7k | 1 → Net-(JP7-Pad3), 2 → SCL_OUT | Optional via JP7 to VCC. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0294/README.md) |
| R7 | 4.7k | 1 → Net-(JP6-Pad3), 2 → TX_SDA_MISO_IN | Optional via JP6 to VCC. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0293/README.md) |
| R8 | 4.7k | 1 → Net-(JP6-Pad1), 2 → RX_SCL_MOSI_IN | Optional via JP6 to VCC. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0293/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
