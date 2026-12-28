<!-- atlas-category:start -->
# Indicator LED · STM32F103 Bluepill

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0762 · d245e1

Shows power, activity or state.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_stm32f103_bluepill_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_stm32/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_stm32f103_bluepill_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | LED | 1 → GND, 2 → Net-(D1-A) | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_status_power/example/example_0146/README.md) |
| D2 | LED | 1 → /PC13, 2 → Net-(D2-A) | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0351/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
