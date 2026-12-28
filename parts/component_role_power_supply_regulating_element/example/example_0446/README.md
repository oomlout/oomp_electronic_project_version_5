<!-- atlas-category:start -->
# Regulating element · Spark Fun GPS RTK Surveyor

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0446 · 8f7450

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_surveyor_spark_fun_gps_rtk_surveyor_current/README.md) · [Board pattern](../../../board_pattern_gnss_rtk/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_surveyor_spark_fun_gps_rtk_surveyor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | 3.3V | 1 → 5V, 2 → GND, 3 → 5V, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112k | [B16](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0115/README.md) |
| U4 | 3.3V | 1 → V_BATT, 2 → GND, 3 → V_BATT, 5 → BACKUP | Primary device in power supply/linear regulator/ap2112k | [B17](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0116/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
