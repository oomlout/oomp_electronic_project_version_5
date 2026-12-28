<!-- atlas-category:start -->
# Regulating element · GNSS Flex Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0222 · 440156

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_flex_breakout_gnss_flex_breakout_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_flex_breakout_gnss_flex_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | RT9080-3.3 | 1 → 5V, 2 → GND, 3 → 5V, 5 → Net-(U1-VOUT) | Primary device in power supply/linear regulator/rt9080 | [B10](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0013/README.md) |
| U4 | AP7361C-3.3V | 1 → 3.3V, 4 → GND, 5 → 3V3_EN, 8 → 5V, 9 → GND | Primary device in power supply/linear regulator | [B9](../../../functional_block_power_supply_linear_regulator/example/example_0061/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
