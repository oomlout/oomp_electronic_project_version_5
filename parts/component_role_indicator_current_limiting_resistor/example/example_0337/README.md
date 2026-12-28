<!-- atlas-category:start -->
# LED current-limiting resistor · SparkFun Thing Plus - ESP32-C5

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0337 · 69d444

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c5_spark_fun_thing_plus_esp32_c5_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c5_spark_fun_thing_plus_esp32_c5_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R7 | 4.7k | 1 → Net-(JP4-B), 2 → Net-(D4-K) | Only D4 and R7 share Net-(D4-K) | [B4](../../../functional_block_indicator_status_power/example/example_0243/README.md) |
| R8 | 4.7k | 1 → Net-(JP5-B), 2 → Net-(D5-K) | Only D5 and R8 share Net-(D5-K) | [B5](../../../functional_block_indicator_status_power/example/example_0244/README.md) |
| R11 | 4.7k | 1 → Net-(JP8-A), 2 → Net-(D6-K) | Only D6 and R11 share Net-(D6-K) | [B6](../../../functional_block_indicator_activity/example/example_0594/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
