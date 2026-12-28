<!-- atlas-category:start -->
# Reset switch · Spark Fun Qwiic Micro SAMD21 E

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0256 · c822b8

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_micro_samd21_e_spark_fun_qwiic_micro_samd21_e_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_samd/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_micro_samd21_e_spark_fun_qwiic_micro_samd21_e_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| S2 | MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM | 1 → GND, 2 → GND, 3 → ~{RESET}, 4 → ~{RESET} | Switch connects reset to GND | [B1](../../../functional_block_programming_reset/example/example_0199/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
