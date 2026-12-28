<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Blynk Board ESP8266

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0368 · 73e883

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_blynk_board_esp8266_spark_fun_blynk_board_esp8266_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_blynk_board_esp8266_spark_fun_blynk_board_esp8266_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 1K | 1 → Net-(U1-STAT), 2 → Net-(D1-PadC) | Only D1 and R2 share Net-(D1-PadC) | [B6](../../../functional_block_indicator_activity/example/example_0619/README.md) |
| R11 | 330 | 1 → Net-(D3-PadC), 2 → GND | Only D3 and R11 share Net-(D3-PadC) | [B4](../../../functional_block_indicator_activity/example/example_0618/README.md) |
| R12 | 1K | 1 → VCC, 2 → Net-(D5-PadA) | Only D5 and R12 share Net-(D5-PadA) | [B5](../../../functional_block_indicator_status_power/example/example_0252/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
