<!-- atlas-category:start -->
# Output bypass capacitor · SparkFun Allband GNSS RTK Breakout - mosaic-G5 P3

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0502 · ce13b9

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_mosaic_g5_p3_spark_fun_gnss_mosaic_g5_p3_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_mosaic_g5_p3_spark_fun_gnss_mosaic_g5_p3_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C14 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VOUT on 3.3V | [B7](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0031/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
