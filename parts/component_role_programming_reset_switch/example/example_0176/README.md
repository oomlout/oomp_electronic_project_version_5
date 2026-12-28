<!-- atlas-category:start -->
# Reset switch · Adafruit Neo Key Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0176 · 8a7ed4

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_adafruit_adafruit_neo_key_feather_wing_pcb_adafruit_neo_key_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_input_shield_keyboard/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_neo_key_feather_wing_pcb_adafruit_neo_key_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SW3 | SWITCH_SPST_TACT_RA | 1 → ~{RESET}, 2 → GND | Switch connects reset to GND | [B10](../../../functional_block_input_switch/example/example_0232/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
