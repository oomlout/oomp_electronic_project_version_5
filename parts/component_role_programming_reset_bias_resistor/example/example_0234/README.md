<!-- atlas-category:start -->
# Reset bias resistor · Adafruit Matrix Portal M4

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0234 · a7e35e

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_matrix_portal_m4_pcb_adafruit_matrix_portal_m4_current/README.md) · [Board pattern](../../../board_pattern_lighting_controller/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_matrix_portal_m4_pcb_adafruit_matrix_portal_m4_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R15 | 10K | 1 → ESP_RESET, 2 → GND | Reset connected to GND | [B46](../../../functional_block_programming_reset_bias/example/example_0050/README.md) |
| R8 | 5.1K | 1 → ~{RESET}, 2 → 3.3V | Reset connected to 3.3V | [B47](../../../functional_block_programming_reset_bias/example/example_0051/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
