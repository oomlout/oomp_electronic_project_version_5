<!-- atlas-category:start -->
# LED current-limiting resistor · STM32F103 Bluepill

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0684 · d245e1

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_stm32f103_bluepill_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_stm32/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_stm32f103_bluepill_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 1k | 1 → +3.3V, 2 → Net-(D1-A) | Only D1 and R6 share Net-(D1-A) | [B4](../../../functional_block_indicator_status_power/example/example_0146/README.md) |
| R7 | 1k | 1 → +3.3V, 2 → Net-(D2-A) | Only D2 and R7 share Net-(D2-A) | [B5](../../../functional_block_indicator_activity/example/example_0351/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
