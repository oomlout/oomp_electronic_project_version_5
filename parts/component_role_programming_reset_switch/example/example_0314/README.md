<!-- atlas-category:start -->
# Reset switch · Adafruit VS1053 Headphone Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0314 · f6776d

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_adafruit_adafruit_music_maker_feather_wing_pcb_adafruit_vs1053_headphone_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_audio_shield_spi/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_music_maker_feather_wing_pcb_adafruit_vs1053_headphone_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SW1 | KMR2 | A → AGND, B → ~{RESET}, A' → AGND, B' → ~{RESET} | Switch connects reset to AGND | [B25](../../../functional_block_input_switch/example/example_0407/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
