<!-- atlas-category:start -->
# Indicator LED · Raspberry Pi Pico 2040

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0130 · 231741

Shows power, activity or state.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_raspberry_pi_pico_2040_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2040/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_raspberry_pi_pico_2040_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D2 | LED | 1 → GND, 2 → /LED_3V3 | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_status_power/example/example_0142/README.md) |
| D3 | LED | 1 → GND, 2 → /LED_BUILT_IN2 | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0347/README.md) |
| D4 | LED | 1 → GND, 2 → /LED_BUILT_IN1 | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0348/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
