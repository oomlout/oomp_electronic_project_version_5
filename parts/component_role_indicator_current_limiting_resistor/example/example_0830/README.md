<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Thing Plus ESP32 WROOM C

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0830 · feec75

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_wroom_c_spark_fun_thing_plus_esp32_wroom_c_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0013/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_wroom_c_spark_fun_thing_plus_esp32_wroom_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 1k | 1 → Net-(JP2-Pad1), 2 → CHG_LED | Only D1 and R3 share CHG_LED | [B7](../../../functional_block_indicator_activity/example/example_0992/README.md) |
| R34 | 1k | 1 → Net-(JP1-Pad1), 2 → Net-(D12-PadA) | Only D12 and R34 share Net-(D12-PadA) | [B6](../../../functional_block_indicator_status_power/example/example_0372/README.md) |
| R4 | 1k | 1 → ESP_13/GPIO0/LED, 2 → Net-(D3-PadA) | Only D3 and R4 share Net-(D3-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0991/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
