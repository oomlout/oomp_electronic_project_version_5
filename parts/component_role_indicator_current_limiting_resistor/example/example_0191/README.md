<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Io T Red Board ESP32

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0191 · 3ccaa4

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_spark_fun_io_t_red_board_esp32_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_spark_fun_io_t_red_board_esp32_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 1k | 1 → Net-(LED_TX0-Pad2), 2 → Net-(D2-PadC) | Only D2 and R4 share Net-(D2-PadC) | [B7](../../../functional_block_indicator_activity/example/example_0494/README.md) |
| R5 | 1k | 1 → Net-(LED_RX0-Pad2), 2 → Net-(D3-PadC) | Only D3 and R5 share Net-(D3-PadC) | [B9](../../../functional_block_indicator_activity/example/example_0495/README.md) |
| R21 | 1k | 1 → Net-(D4-PadC), 2 → Net-(LED_CHG0-Pad1) | Only D4 and R21 share Net-(D4-PadC) | [B10](../../../functional_block_indicator_activity/example/example_0493/README.md) |
| R8 | 2.2k | 1 → Net-(LED_PWR0-Pad2), 2 → Net-(D5-PadC) | Only D5 and R8 share Net-(D5-PadC) | [B8](../../../functional_block_indicator_status_power/example/example_0204/README.md) |
| R9 | 4.7k | 1 → Net-(LED_18-Pad2), 2 → Net-(D6-PadC) | Only D6 and R9 share Net-(D6-PadC) | [B6](../../../functional_block_indicator_activity/example/example_0492/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
