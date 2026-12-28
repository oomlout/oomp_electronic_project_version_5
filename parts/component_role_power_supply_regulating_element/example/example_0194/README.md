<!-- atlas-category:start -->
# Regulating element · Spark Fun LTE GNSS Breakout SARA R510 M8 S

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0194 · 3c01c2

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_lte_gnss_breakout_sara_r510_m8_s_spark_fun_lte_gnss_breakout_sara_r510_m8_s_current/README.md) · [Board pattern](../../../board_pattern_radio_cellular/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_lte_gnss_breakout_sara_r510_m8_s_spark_fun_lte_gnss_breakout_sara_r510_m8_s_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U3 | 3.3V | 1 → VIN, 2 → GND, 3 → ANT_REG_EN, 5 → N$24 | Primary device in power supply/linear regulator/ap2112k | [B13](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0093/README.md) |
| U5 | AP7361C-33FGE | 1 → VREG_3.3V, 4 → GND, 5 → 3.3V_EN, 8 → VIN, EP → GND | Primary device in power supply/linear regulator | [B12](../../../functional_block_power_supply_linear_regulator/example/example_0055/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
