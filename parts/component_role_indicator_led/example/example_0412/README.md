<!-- atlas-category:start -->
# Indicator LED · Spark Fun Blynk Board ESP8266

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0412 · 73e883

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_blynk_board_esp8266_spark_fun_blynk_board_esp8266_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_blynk_board_esp8266_spark_fun_blynk_board_esp8266_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | Yellow | A → V_USB, C → Net-(D1-PadC) | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_activity/example/example_0619/README.md) |
| D3 | BLUE | A → GPIO5, C → Net-(D3-PadC) | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0618/README.md) |
| D5 | RED | A → Net-(D5-PadA), C → Net-(D5-PadC) | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_status_power/example/example_0252/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
