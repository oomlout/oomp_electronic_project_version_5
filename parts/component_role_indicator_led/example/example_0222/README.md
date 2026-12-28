<!-- atlas-category:start -->
# Indicator LED · Spark Fun Io T Red Board ESP32

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0222 · 3ccaa4

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_spark_fun_io_t_red_board_esp32_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_spark_fun_io_t_red_board_esp32_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D2 | GREEN | A → 3.3V, C → Net-(D2-PadC) | Two-terminal LED in an indicator circuit | [B7](../../../functional_block_indicator_activity/example/example_0494/README.md) |
| D3 | Yellow | A → 3.3V, C → Net-(D3-PadC) | Two-terminal LED in an indicator circuit | [B9](../../../functional_block_indicator_activity/example/example_0495/README.md) |
| D4 | Yellow | A → 5V_CHG, C → Net-(D4-PadC) | Two-terminal LED in an indicator circuit | [B10](../../../functional_block_indicator_activity/example/example_0493/README.md) |
| D5 | RED | A → 3.3V, C → Net-(D5-PadC) | Two-terminal LED in an indicator circuit | [B8](../../../functional_block_indicator_status_power/example/example_0204/README.md) |
| D6 | BLUE | A → ESP32_GPIO18_SCK, C → Net-(D6-PadC) | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_activity/example/example_0492/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
