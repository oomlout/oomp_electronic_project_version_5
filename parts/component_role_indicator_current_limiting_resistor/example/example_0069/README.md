<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun ESP8266 Wi Fi Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0069 · 14ee5a

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_esp8266_wi_fi_shield_spark_fun_esp8266_wi_fi_shield_current/README.md) · [Board pattern](../../../board_pattern_radio_shield_uart/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp8266_wi_fi_shield_spark_fun_esp8266_wi_fi_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 200 | 1 → Net-(D1-PadC), 2 → GND | Only D1 and R2 share Net-(D1-PadC) | [B5](../../../functional_block_indicator_status_power/example/example_0170/README.md) |
| R6 | 200 | 1 → GPIO5, 2 → Net-(D2-PadC) | Only D2 and R6 share Net-(D2-PadC) | [B4](../../../functional_block_indicator_activity/example/example_0389/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
