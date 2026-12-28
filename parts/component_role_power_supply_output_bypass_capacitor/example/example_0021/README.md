<!-- atlas-category:start -->
# Output bypass capacitor · SparkFun IoT RedBoard - ESP32-P4 &amp; ESP32-C5 (WiFi/BLE)

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0021 · 087d07

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C18 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VOUT on 3.3V | [B14](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0071/README.md) |
| C47 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VOUT on 3.3V | [B14](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0071/README.md) |
| C5 | 2.2uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VOUT on 3.3V | [B14](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0071/README.md) |
| C56 | 2.2uF | 1 → 3.3V_P, 2 → GND | Recorded association with U6 at VOUT on 3.3V_P | [B15](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0072/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
