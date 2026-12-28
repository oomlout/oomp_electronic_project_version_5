<!-- atlas-category:start -->
# Input bypass capacitor · SparkFun Qwiic Pro Mini - ESP32

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0289 · 7c6de6

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_esp32_qwiic_pro_mini_spark_fun_esp32_qwiic_pro_mini_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wifi/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_esp32_qwiic_pro_mini_spark_fun_esp32_qwiic_pro_mini_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → VCC, 2 → GND | Recorded association with U2 at VIN on VCC | [B6](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0106/README.md) |
| C2 | 1.0uF | 1 → VCC, 2 → GND | Recorded association with U2 at VIN on VCC | [B6](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0106/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
