<!-- atlas-category:start -->
# Reset bias resistor · Adafruit Sparkle Motion Stick

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0153 · 6a95c0

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_sparkle_motion_stick_pcb_adafruit_sparkle_motion_stick_current/README.md) · [Board pattern](../../../board_pattern_lighting_controller_wifi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_sparkle_motion_stick_pcb_adafruit_sparkle_motion_stick_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 10K | 1 → ~{RESET}, 2 → 3.3V | Reset connected to 3.3V | [B1](../../../functional_block_programming_boot/example/example_0011/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
