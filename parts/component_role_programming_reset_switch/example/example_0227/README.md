<!-- atlas-category:start -->
# Reset switch · Adafruit Pi Cowbell DVI Output for Pico

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0227 · b078c7

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_dvi_output_adafruit_pi_cowbell_dvi_output_for_pico_current/README.md) · [Board pattern](../../../board_pattern_host_shield_dvi/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_dvi_output_adafruit_pi_cowbell_dvi_output_for_pico_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SW1 | RKB2 | A → GND, B → !RESET, A' → GND, B' → !RESET | Switch connects reset to GND | [B12](../../../functional_block_input_switch/example/example_0292/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
