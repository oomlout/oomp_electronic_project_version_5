<!-- atlas-category:start -->
# Reset switch · Adafruit Matrix Portal M4

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0208 · a7e35e

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_adafruit_adafruit_matrix_portal_m4_pcb_adafruit_matrix_portal_m4_current/README.md) · [Board pattern](../../../board_pattern_lighting_controller/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_matrix_portal_m4_pcb_adafruit_matrix_portal_m4_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| RST0 | TL3330AF260QG | 1 → GND, 2 → ~{RESET}, MT1 → GND, MT2 → GND | Switch connects reset to GND | [B28](../../../functional_block_input_switch/example/example_0276/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
