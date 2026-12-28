<!-- atlas-category:start -->
# Reset switch · Spark Fun Thing Plus ESP32 WROOM C

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0326 · feec75

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_wroom_c_spark_fun_thing_plus_esp32_wroom_c_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0013/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_wroom_c_spark_fun_thing_plus_esp32_wroom_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| S4 | Reset | 1 → GND, 2 → GND, 3 → ~{RESET}, 4 → ~{RESET} | Switch connects reset to GND | [B30](../../../functional_block_programming_reset/example/example_0227/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
