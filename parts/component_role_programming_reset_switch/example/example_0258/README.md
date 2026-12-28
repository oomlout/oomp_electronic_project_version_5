<!-- atlas-category:start -->
# Reset switch · Spark Fun Free So C2

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0258 · c8cbe4

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_sparkfun_free_soc2_spark_fun_free_so_c2_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_psoc5/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_free_soc2_spark_fun_free_so_c2_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| S1 | SPST-MOM | 1 → !DEBUG_RESET, 3 → GND | Switch connects reset to GND | [B75](../../../functional_block_input_switch/example/example_0681/README.md) |
| S2 | SPST-MOM | 1 → !RESET, 3 → GND | Switch connects reset to GND | [B76](../../../functional_block_input_switch/example/example_0682/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
