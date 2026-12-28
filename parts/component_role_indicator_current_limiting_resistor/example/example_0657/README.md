<!-- atlas-category:start -->
# LED current-limiting resistor · ATmega328P Arduino Uno

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0657 · c82784

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_uno_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_atmega328p/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_uno_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 2k | 1 → /PB5, 2 → /BuiltLed | Only D4 and R6 share /BuiltLed | [B3](../../../functional_block_indicator_activity/example/example_0350/README.md) |
| R7 | 2k | 1 → +5V, 2 → /ONLED | Only D5 and R7 share /ONLED | [B4](../../../functional_block_indicator_status_power/example/example_0145/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
