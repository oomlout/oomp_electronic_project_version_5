<!-- atlas-category:start -->
# Output bypass capacitor · SparkFun Thing Plus - ESP32-S3

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0466 · bdaea9

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_s3_spark_fun_thing_plus_esp32_s3_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_s3_spark_fun_thing_plus_esp32_s3_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10uF | 1 → 3.3V_P, 2 → GND | Recorded association with U1 at VOUT on 3.3V_P | [B9](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0026/README.md) |
| C13 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U6 at VOUT on 3.3V | [B10](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0027/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
