<!-- atlas-category:start -->
# Indicator LED · Qwiic Pocket Dev ESP32 C6

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0188 · 341865

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_pocket_dev_board_esp32_c6_qwiic_pocket_dev_esp32_c6_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wifi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_pocket_dev_board_esp32_c6_qwiic_pocket_dev_esp32_c6_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | LED-RED_0603-KB | A → Net-(D1-PadA), C → Net-(D1-PadC) | Two-terminal LED in an indicator circuit | [B11](../../../functional_block_indicator_status_power/example/example_0197/README.md) |
| D2 | BLUE | A → IO23/STAT, C → Net-(D2-PadC) | Two-terminal LED in an indicator circuit | [B10](../../../functional_block_indicator_activity/example/example_0467/README.md) |
| D4 | Yellow | A → Net-(CHG0-Pad1), C → Net-(U3-STAT) | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0466/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
