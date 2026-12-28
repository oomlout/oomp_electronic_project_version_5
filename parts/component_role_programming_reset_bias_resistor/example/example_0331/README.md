<!-- atlas-category:start -->
# Reset bias resistor · Spark Fun Micro Mod Input and Display Carrier

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0331 · eaa3a9

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_input_and_display_carrier_spark_fun_micro_mod_input_and_display_carrier_current/README.md) · [Board pattern](../../../board_pattern_display_spi/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_input_and_display_carrier_spark_fun_micro_mod_input_and_display_carrier_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R10 | 100k | 1 → !DISP_RST, 2 → 3.3V | Reset connected to 3.3V | [B10](../../../functional_block_analog_rail_bias/example/example_2001/README.md) |
| R3 | 100k | 1 → !RESET, 2 → 3.3V | Reset connected to 3.3V | [B31](../../../functional_block_programming_reset_bias/example/example_0169/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
