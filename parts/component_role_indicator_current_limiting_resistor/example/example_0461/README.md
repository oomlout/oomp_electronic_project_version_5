<!-- atlas-category:start -->
# LED current-limiting resistor · Adafruit Mini Sparkle Motion

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0461 · 8f8b04

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_adafruit_adafruit_mini_sparkle_motion_pcb_adafruit_mini_sparkle_motion_current/README.md) · [Board pattern](../../../board_pattern_lighting_controller/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_mini_sparkle_motion_pcb_adafruit_mini_sparkle_motion_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R8 | 10K | 1 → LED, 2 → Net-(D3-PadA) | Only D3 and R8 share Net-(D3-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0210/README.md) |
| R9 | 47K | 1 → Net-(D4-PadA), 2 → +5V | Only D4 and R9 share Net-(D4-PadA) | [B4](../../../functional_block_indicator_status_power/example/example_0070/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
