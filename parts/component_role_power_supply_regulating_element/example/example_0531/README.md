<!-- atlas-category:start -->
# Regulating element · Red VThing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0531 · a80b4f

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_red_v_thing_plus_red_vthing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0017/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_red_v_thing_plus_red_vthing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | AP2127K-1.8V | 1 → 5V, 2 → GND, 3 → CORE_ENABLE, 5 → 1.8V | Primary device in power supply/linear regulator/ap2127 | [B11](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0031/README.md) |
| U3 | AP2112-3.3V | 1 → 5V, 2 → GND, 3 → EN, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112 | [B10](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0051/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
