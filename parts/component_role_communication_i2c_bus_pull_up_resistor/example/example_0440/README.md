<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun Micro Mod Input and Display Carrier

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0440 · eaa3a9

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_input_and_display_carrier_spark_fun_micro_mod_input_and_display_carrier_current/README.md) · [Board pattern](../../../board_pattern_display_spi/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_input_and_display_carrier_spark_fun_micro_mod_input_and_display_carrier_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R7 | 2.2k | 1 → SCL, 2 → N$1 | Optional via I2C0 to 3.3V. Jumper state unknown | [B6](../../../functional_block_communication_i2c_pullups/example/example_0324/README.md) |
| R8 | 2.2k | 1 → SDA, 2 → N$2 | Optional via I2C0 to 3.3V. Jumper state unknown | [B6](../../../functional_block_communication_i2c_pullups/example/example_0324/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
