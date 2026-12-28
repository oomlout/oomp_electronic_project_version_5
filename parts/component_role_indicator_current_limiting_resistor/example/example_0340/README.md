<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit Sparkle Motion Stick

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0340 · 6a95c0

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_sparkle_motion_stick_pcb_adafruit_sparkle_motion_stick_current/README.md) · [Board pattern](../../../board_pattern_lighting_controller_wifi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_sparkle_motion_stick_pcb_adafruit_sparkle_motion_stick_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R8 | 10K | 1 → LED, 2 → Net-(D3-PadA) | Only D3 and R8 share Net-(D3-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0153/README.md) |
| R9 | 100K | 1 → Net-(D4-PadA), 2 → +5V | Only D4 and R9 share Net-(D4-PadA) | [B3](../../../functional_block_indicator_status_power/example/example_0051/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
