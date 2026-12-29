<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun ENS160 BME280 Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0348 · 91f4a3

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_environmental_combo_breakout_ens160_bme280_qwiic_spark_fun_ens160_bme280_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_multi_parameter/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_environmental_combo_breakout_ens160_bme280_qwiic_spark_fun_ens160_bme280_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C5 | 1.0uF | 1 → 1.8V, 2 → GND | Recorded association with U1 at OUT on 1.8V | [B4](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0030/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
