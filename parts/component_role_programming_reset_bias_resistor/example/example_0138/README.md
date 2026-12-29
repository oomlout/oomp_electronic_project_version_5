<!-- atlas-category:start -->
# Reset bias resistor · Adafruit MPL115 A2 Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0138 · 60a096

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_mpl115_a2_breakout_pcb_adafruit_mpl115_a2_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_atmospheric_pressure/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_mpl115_a2_breakout_pcb_adafruit_mpl115_a2_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 10K | 1 → RESET, 2 → VDD | Reset connected to VDD | [B6](../../../functional_block_programming_reset_bias/example/example_0029/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
