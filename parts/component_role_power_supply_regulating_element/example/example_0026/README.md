<!-- atlas-category:start -->
# Regulating element · SparkFun IoT RedBoard - ESP32-P4 &amp; ESP32-C5 (WiFi/BLE)

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0026 · 087d07

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U10 | LM1117-ADJ | 1 → Net-(U10-ADJ), 2 → 5V_BAR, 3 → VIN | Primary device in power supply/linear regulator | [B13](../../../functional_block_power_supply_linear_regulator/example/example_0041/README.md) |
| U2 | AP2112K-3.3 | 1 → VRAW, 2 → GND, 3 → VRAW, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112k | [B14](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0071/README.md) |
| U5 | TLV62569 | 1 → EN_DCDC, 2 → GND, 3 → Net-(U5-LX), 4 → 3.3V, 5 → FB_DCDC | Primary device in power supply/switching converter/tlv62569 | [B108](../../../functional_block_power_supply_switching_converter_tlv62569/example/example_0003/README.md) |
| U6 | AP2112K-3.3 | 1 → VRAW, 2 → GND, 3 → VRAW, 5 → 3.3V_P | Primary device in power supply/linear regulator/ap2112k | [B15](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0072/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
