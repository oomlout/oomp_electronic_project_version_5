<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun ESP8266 Thinga

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0600 · b75af0

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_esp8266_thing_spark_fun_esp8266_thinga_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp8266/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp8266_thing_spark_fun_esp8266_thinga_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 200 | 1 → Net-(U2-STAT), 2 → Net-(D1-PadC) | Only D1 and R2 share Net-(D1-PadC) | [B6](../../../functional_block_indicator_activity/example/example_0811/README.md) |
| R8 | 200 | 1 → Net-(D2-PadC), 2 → GND | Only D2 and R8 share Net-(D2-PadC) | [B4](../../../functional_block_indicator_activity/example/example_0810/README.md) |
| R16 | 200 | 1 → Net-(D4-PadC), 2 → GND | Only D4 and R16 share Net-(D4-PadC) | [B5](../../../functional_block_indicator_status_power/example/example_0170/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
