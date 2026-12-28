<!-- atlas-category:start -->
# Indicator LED · Adafruit Bluefruit EZ Key

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0006 · 021764

Shows power, activity or state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bluefruit_ez_key_pcb_adafruit_bluefruit_ez_key_current/README.md) · [Board pattern](../../../board_pattern_radio_keyboard/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bluefruit_ez_key_pcb_adafruit_bluefruit_ez_key_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | RED | A → Net-(LED1-PadA), C → GND | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_activity/example/example_0003/README.md) |
| LED2 | GREEN | A → RTS, C → Net-(LED2-PadC) | Two-terminal LED in an indicator circuit | [B1](../../../functional_block_indicator_activity/example/example_0002/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
