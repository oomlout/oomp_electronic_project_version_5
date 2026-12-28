<!-- atlas-category:start -->
# Regulating element · Spark Fun RTK Facet L Band Main

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0663 · d0f9d9

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_l_band_main_current/README.md) · [Board pattern](../../../board_pattern_gnss_rtk/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_l_band_main_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U12 | AP2112K-3.3V | 1 → VOUT, 2 → GND, 3 → ESP_14/PERIPHERAL_POWER/MTMS, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112k | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0139/README.md) |
| U2 | AP2112K-3.3V | 1 → VOUT, 2 → GND, 3 → VOUT, 5 → ESP_3V3 | Primary device in power supply/linear regulator/ap2112k | [B10](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0140/README.md) |
| U4 | STLQ015-3.3V | 1 → V_BATT, 2 → GND, 3 → V_BATT, 5 → ZED_BACKUP | Primary device in power supply/linear regulator | [B8](../../../functional_block_power_supply_linear_regulator/example/example_0108/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
