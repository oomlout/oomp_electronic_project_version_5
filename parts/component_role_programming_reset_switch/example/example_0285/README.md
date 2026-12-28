<!-- atlas-category:start -->
# Reset switch · Adafruit 2.4in TFT Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0285 · e177d4

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_adafruit_adafruit_2_4_tft_feather_wing_pcb_adafruit_2_4in_tft_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_display_shield_spi/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_2_4_tft_feather_wing_pcb_adafruit_2_4in_tft_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SW3 | RA TACT | 1 → !RESET, 2 → GND, MT1 → GND, MT2 → GND | Switch connects reset to GND | [B21](../../../functional_block_input_switch/example/example_0375/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
