<!-- atlas-category:start -->
# LED current-limiting resistor · SparkFun Thing Plus - ESP32-S3

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0624 · bdaea9

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_s3_spark_fun_thing_plus_esp32_s3_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_s3_spark_fun_thing_plus_esp32_s3_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R7 | 330 | 1 → ESP0/STAT, 2 → Net-(D1-A) | Only D1 and R7 share Net-(D1-A) | [B4](../../../functional_block_indicator_activity/example/example_0825/README.md) |
| R14 | 1k | 1 → Net-(D4-A), 2 → Net-(JP3-A) | Only D4 and R14 share Net-(D4-A) | [B6](../../../functional_block_indicator_activity/example/example_0826/README.md) |
| R9 | 4.7k | 1 → Net-(JP1-A), 2 → Net-(D5-A) | Only D5 and R9 share Net-(D5-A) | [B5](../../../functional_block_indicator_status_power/example/example_0316/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
