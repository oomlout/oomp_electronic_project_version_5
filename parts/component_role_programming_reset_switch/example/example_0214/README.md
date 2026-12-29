<!-- atlas-category:start -->
# Reset switch · Adafruit Dot Star Wing

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0214 · aa1677

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_adafruit_adafruit_dot_star_feather_wing_pcb_adafruit_dot_star_wing_current/README.md) · [Board pattern](../../../board_pattern_lighting_addressable_led/example/example_0026/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_dot_star_feather_wing_pcb_adafruit_dot_star_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SW1 | KMR2 | A → RESET, B → GND, A' → RESET, B' → GND | Switch connects reset to GND | [B20](../../../functional_block_input_switch/example/example_0350/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
