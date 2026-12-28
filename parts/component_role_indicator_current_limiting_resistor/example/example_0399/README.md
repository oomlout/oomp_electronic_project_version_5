<!-- atlas-category:start -->
# LED current-limiting resistor · SparkFun Qwiic Pro Mini - ESP32

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0399 · 7c6de6

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_esp32_qwiic_pro_mini_spark_fun_esp32_qwiic_pro_mini_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wifi/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_esp32_qwiic_pro_mini_spark_fun_esp32_qwiic_pro_mini_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 1k | 1 → ESP_0/STAT, 2 → Net-(D1-A) | Only D1 and R2 share Net-(D1-A) | [B3](../../../functional_block_indicator_activity/example/example_0651/README.md) |
| R5 | 1k | 1 → Net-(JP1-A), 2 → Net-(D2-A) | Only D2 and R5 share Net-(D2-A) | [B4](../../../functional_block_indicator_status_power/example/example_0263/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
