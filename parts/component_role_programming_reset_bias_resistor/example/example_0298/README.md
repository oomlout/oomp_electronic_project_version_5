<!-- atlas-category:start -->
# Reset bias resistor · Adafruit ADG728 1 to 8 Analog Matrix Switch

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0298 · cf12e6

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_adg728_1_to_8_analog_matrix_switch_pcb_adafruit_adg728_1_to_8_analog_matrix_switch_current/README.md) · [Board pattern](../../../board_pattern_analog_switch/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_adg728_1_to_8_analog_matrix_switch_pcb_adafruit_adg728_1_to_8_analog_matrix_switch_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 10K | 1 → VCC, 2 → ~{RESET} | Reset connected to VCC | [B8](../../../functional_block_programming_reset_bias/example/example_0067/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
