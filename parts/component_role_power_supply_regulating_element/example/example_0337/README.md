<!-- atlas-category:start -->
# Regulating element · Spark Fun Micro View

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0337 · 6b229a

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_micro_view_spark_fun_micro_view_current/README.md) · [Board pattern](../../../board_pattern_display_controller_oled/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_view_spark_fun_micro_view_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | MIC5205 3.3V | 1 → 5V, 2 → GND, 3 → D4/3.3V_EN, 5 → 3.3V | Primary device in power supply/linear regulator/mic5205 | [B4](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0009/README.md) |
| U2 | SPX3819M5-L-5-0 | 1 → VIN, 2 → GND, 3 → VIN, 5 → 5V | Primary device in power supply/linear regulator | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0080/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
