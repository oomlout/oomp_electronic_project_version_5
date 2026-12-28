<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun Micro Mod DA16200 Function

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0052 · 1c50ce

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_da16200_function_spark_fun_micro_mod_da16200_function_current/README.md) · [Board pattern](../../../board_pattern_radio_wifi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_da16200_function_spark_fun_micro_mod_da16200_function_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R10 | 4.7k | 1 → I2C_SDA, 2 → Net-(JP2-Pad1) | Optional via JP2 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0124/README.md) |
| R6 | 4.7k | 1 → I2C_SCL, 2 → Net-(JP2-Pad3) | Optional via JP2 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0124/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
