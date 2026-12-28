<!-- atlas-category:start -->
# I²C bus pull-up resistor · Thing Plus MGM240 P

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0386 · c84430

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_mgm240_p_thing_plus_mgm240_p_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_mgm240p/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_mgm240_p_thing_plus_mgm240_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R12 | 2.2k | 1 → DBG_SDA, 2 → 3.3V | Direct pull-up to 3.3V | [B7](../../../functional_block_communication_i2c_pullups/example/example_0306/README.md) |
| R16 | 2.2k | 1 → DBG_SCL, 2 → 3.3V | Direct pull-up to 3.3V | [B7](../../../functional_block_communication_i2c_pullups/example/example_0306/README.md) |
| R7 | 2.2k | 1 → SCL/PB03, 2 → Net-(I2C0-Pad3) | Optional via I2C0 to 3.3V. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0305/README.md) |
| R8 | 2.2k | 1 → SDA/PB04, 2 → Net-(I2C0-Pad1) | Optional via I2C0 to 3.3V. Jumper state unknown | [B3](../../../functional_block_communication_i2c_pullups/example/example_0305/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
