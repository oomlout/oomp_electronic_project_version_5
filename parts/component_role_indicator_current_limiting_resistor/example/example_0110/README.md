<!-- atlas-category:start -->
# LED current-limiting resistor · Raspberry Pi Pico 2040

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0110 · 231741

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_raspberry_pi_pico_2040_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2040/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_raspberry_pi_pico_2040_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R12 | 1k | 1 → +3.3V, 2 → /LED_3V3 | Only D2 and R12 share /LED_3V3 | [B3](../../../functional_block_indicator_status_power/example/example_0142/README.md) |
| R13 | 1k | 1 → /GPIO23, 2 → /LED_BUILT_IN2 | Only D3 and R13 share /LED_BUILT_IN2 | [B4](../../../functional_block_indicator_activity/example/example_0347/README.md) |
| R14 | 1k | 1 → /GPIO25, 2 → /LED_BUILT_IN1 | Only D4 and R14 share /LED_BUILT_IN1 | [B5](../../../functional_block_indicator_activity/example/example_0348/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
