<!-- atlas-category:start -->
# Indicator LED · Lilypad Arduino USB

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0216 · 3b730e

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_lily_pad_arduino_usb_lilypad_arduino_usb_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wearable/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lily_pad_arduino_usb_lilypad_arduino_usb_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | RED | A → Net-(LED1-PadA), C → Net-(U1-STAT) | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0480/README.md) |
| LED2 | RED | A → 3.3V, C → Net-(LED2-PadC) | Two-terminal LED in an indicator circuit | [B5](../../../functional_block_indicator_activity/example/example_0481/README.md) |
| LED3 | RED | A → 3.3V, C → Net-(LED3-PadC) | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_activity/example/example_0482/README.md) |
| LED4 | RED | A → Net-(LED4-PadA), C → GND | Two-terminal LED in an indicator circuit | [B7](../../../functional_block_indicator_activity/example/example_0483/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
