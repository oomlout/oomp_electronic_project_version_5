<!-- atlas-category:start -->
# Reset switch · Adafruit SIM808 Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0016 · 10b229

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fona808_shield_pcb_adafruit_sim808_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_cellular/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fona808_shield_pcb_adafruit_sim808_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SW1 | EVQQ2 | A → GND, B → RST, A' → GND, B' → RST | Switch connects reset to GND | [B49](../../../functional_block_input_switch/example/example_0042/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
