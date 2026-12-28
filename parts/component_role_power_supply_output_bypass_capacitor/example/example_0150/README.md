<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun Io T Red Board ESP32

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0150 · 3ccaa4

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_spark_fun_io_t_red_board_esp32_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_spark_fun_io_t_red_board_esp32_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C13 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U4 at OUT on 3.3V | [B13](../../../functional_block_power_supply_linear_regulator_xc6222/example/example_0006/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
