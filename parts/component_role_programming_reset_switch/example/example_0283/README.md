<!-- atlas-category:start -->
# Reset switch · Adafruit 3.5in 480x320 Feather Wing Capacitive

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0283 · e05817

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_adafruit_adafruit_3_5in_capacitive_touch_tft_feather_wing_pcb_adafruit_3_5in_480x320_feather_wing_capacitive_current/README.md) · [Board pattern](../../../board_pattern_display_shield_spi/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_3_5in_capacitive_touch_tft_feather_wing_pcb_adafruit_3_5in_480x320_feather_wing_capacitive_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| RESET0 | SPST_RA | 1 → GND, 2 → ~{RESET}, MT1 → GND, MT2 → GND | Switch connects reset to GND | [B15](../../../functional_block_input_switch/example/example_0374/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
