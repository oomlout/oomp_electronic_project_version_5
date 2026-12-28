<!-- atlas-category:start -->
# Indicator LED · ATmega328P Arduino Uno

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0735 · c82784

Shows power, activity or state.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_uno_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_atmega328p/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_uno_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D4 | LED | 1 → GND, 2 → /BuiltLed | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0350/README.md) |
| D5 | LED | 1 → GND, 2 → /ONLED | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_status_power/example/example_0145/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
