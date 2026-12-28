<!-- atlas-category:start -->
# Regulating element · SparkFun Thing Plus - ESP32-C5

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0330 · 69d444

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c5_spark_fun_thing_plus_esp32_c5_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c5_spark_fun_thing_plus_esp32_c5_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | RT9080-3.3 | 1 → VIN, 2 → GND, 3 → EN, 5 → 3.3V | Primary device in power supply/linear regulator/rt9080 | [B8](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0017/README.md) |
| U4 | RT9080-3.3 | 1 → VIN, 2 → GND, 3 → Net-(JP3-B), 5 → 3.3V_P | Primary device in power supply/linear regulator/rt9080 | [B9](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0018/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
