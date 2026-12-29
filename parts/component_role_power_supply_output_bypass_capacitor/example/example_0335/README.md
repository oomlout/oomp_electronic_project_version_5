<!-- atlas-category:start -->
# Output bypass capacitor · SGP30 Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0335 · 8be24d

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_air_quality_sensor_sgp30_sgp30_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_air_quality/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_air_quality_sensor_sgp30_sgp30_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 1.0uF | 1 → 1.8V, 2 → GND | Recorded association with U2 at OUT on 1.8V | [B6](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0029/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
