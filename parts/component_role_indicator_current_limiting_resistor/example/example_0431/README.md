<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit MIDI Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0431 · 85c7ea

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_midi_feather_wing_pcb_adafruit_midi_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_interface_midi/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_midi_feather_wing_pcb_adafruit_midi_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 2.2K | 1 → 3.3V, 2 → N$1 | Only D2 and R5 share N$1 | [B3](../../../functional_block_indicator_activity/example/example_0183/README.md) |
| R6 | 2.2K | 1 → 3.3V, 2 → N$2 | Only D3 and R6 share N$2 | [B4](../../../functional_block_indicator_activity/example/example_0184/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
