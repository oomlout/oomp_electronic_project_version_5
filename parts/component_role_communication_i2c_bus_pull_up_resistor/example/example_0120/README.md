<!-- atlas-category:start -->
# I²C bus pull-up resistor · Qwiic Mux

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0120 · 40c8f9

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_mux_tca9548_a_qwiic_mux_current/README.md) · [Board pattern](../../../board_pattern_interface_i2c_multiplexer/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_mux_tca9548_a_qwiic_mux_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 4.7k | 1 → 3.3V, 2 → SDA1 | Direct pull-up to 3.3V | [B2](../../../functional_block_communication_i2c_pullups/example/example_0164/README.md) |
| R10 | 4.7k | 1 → 3.3V, 2 → SCL2 | Direct pull-up to 3.3V | [B3](../../../functional_block_communication_i2c_pullups/example/example_0165/README.md) |
| R11 | 4.7k | 1 → 3.3V, 2 → SDA3 | Direct pull-up to 3.3V | [B4](../../../functional_block_communication_i2c_pullups/example/example_0166/README.md) |
| R12 | 4.7k | 1 → 3.3V, 2 → SCL3 | Direct pull-up to 3.3V | [B4](../../../functional_block_communication_i2c_pullups/example/example_0166/README.md) |
| R13 | 4.7k | 1 → 3.3V, 2 → SDA5 | Direct pull-up to 3.3V | [B6](../../../functional_block_communication_i2c_pullups/example/example_0168/README.md) |
| R14 | 4.7k | 1 → 3.3V, 2 → SCL5 | Direct pull-up to 3.3V | [B6](../../../functional_block_communication_i2c_pullups/example/example_0168/README.md) |
| R15 | 4.7k | 1 → 3.3V, 2 → SDA6 | Direct pull-up to 3.3V | [B7](../../../functional_block_communication_i2c_pullups/example/example_0169/README.md) |
| R16 | 4.7k | 1 → 3.3V, 2 → SCL6 | Direct pull-up to 3.3V | [B7](../../../functional_block_communication_i2c_pullups/example/example_0169/README.md) |
| R17 | 4.7k | 1 → 3.3V, 2 → SDA7 | Direct pull-up to 3.3V | [B8](../../../functional_block_communication_i2c_pullups/example/example_0170/README.md) |
| R18 | 4.7k | 1 → 3.3V, 2 → SCL7 | Direct pull-up to 3.3V | [B8](../../../functional_block_communication_i2c_pullups/example/example_0170/README.md) |
| R2 | 4.7k | 1 → 3.3V, 2 → SDA4 | Direct pull-up to 3.3V | [B5](../../../functional_block_communication_i2c_pullups/example/example_0167/README.md) |
| R3 | 4.7k | 1 → 3.3V, 2 → SCL4 | Direct pull-up to 3.3V | [B5](../../../functional_block_communication_i2c_pullups/example/example_0167/README.md) |
| R4 | 4.7k | 1 → Net-(JP4-Pad3), 2 → MAIN_SDA | Optional via JP4 to 3.3V. Jumper state unknown | [B18](../../../functional_block_communication_i2c_pullups/example/example_0163/README.md) |
| R5 | 4.7k | 1 → Net-(JP4-Pad1), 2 → MAIN_SCL | Optional via JP4 to 3.3V. Jumper state unknown | [B18](../../../functional_block_communication_i2c_pullups/example/example_0163/README.md) |
| R6 | 4.7k | 1 → 3.3V, 2 → SDA0 | Direct pull-up to 3.3V | [B1](../../../functional_block_communication_i2c_pullups/example/example_0162/README.md) |
| R7 | 4.7k | 1 → 3.3V, 2 → SCL0 | Direct pull-up to 3.3V | [B1](../../../functional_block_communication_i2c_pullups/example/example_0162/README.md) |
| R8 | 4.7k | 1 → 3.3V, 2 → SCL1 | Direct pull-up to 3.3V | [B2](../../../functional_block_communication_i2c_pullups/example/example_0164/README.md) |
| R9 | 4.7k | 1 → 3.3V, 2 → SDA2 | Direct pull-up to 3.3V | [B3](../../../functional_block_communication_i2c_pullups/example/example_0165/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
