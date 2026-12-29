<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun Air Quality ENS160

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0520 · d8e676

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_indoor_air_quality_sensor_ens160_spark_fun_air_quality_ens160_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_air_quality/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_indoor_air_quality_sensor_ens160_spark_fun_air_quality_ens160_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 1.0uF | 1 → 1.8V, 2 → GND | Recorded association with U1 at OUT on 1.8V | [B4](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0034/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
