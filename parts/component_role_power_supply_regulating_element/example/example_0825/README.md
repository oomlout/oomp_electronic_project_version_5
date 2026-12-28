<!-- atlas-category:start -->
# Regulating element · Spark Fun Thing Plus ESP32 WROOM C

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0825 · feec75

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_wroom_c_spark_fun_thing_plus_esp32_wroom_c_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0013/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_wroom_c_spark_fun_thing_plus_esp32_wroom_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U3 | 3.3V | 1 → VIN, 2 → GND, 3 → TP_EN, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112k | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0159/README.md) |
| U5 | 3.3V | 1 → VIN, 2 → GND, 3 → ESP_0/QPWR, 5 → QWIIC_PWR | Primary device in power supply/linear regulator/ap2112k | [B10](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0160/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
