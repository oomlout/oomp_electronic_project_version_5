<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun RTK Facet L Band Main

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0505 · d0f9d9

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_l_band_main_current/README.md) · [Board pattern](../../../board_pattern_gnss_rtk/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_l_band_main_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C25 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U12 at OUT on 3.3V | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0139/README.md) |
| C26 | 0.1uF | 1 → GND, 2 → 3.3V | Recorded association with U12 at OUT on 3.3V | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0139/README.md) |
| C8 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U12 at OUT on 3.3V | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0139/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
