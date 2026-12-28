<!-- atlas-category:start -->
# Reset switch · Adafruit Feather M0 Adalogger

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0103 · 4da17b

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_m0_adalogger_pcb_adafruit_feather_m0_adalogger_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_samd/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_m0_adalogger_pcb_adafruit_feather_m0_adalogger_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SW1 | SPST_TACT-KMR2 | 1 → ~{RESET}, 2 → GND, 3 → ~{RESET}, 4 → GND | Switch connects reset to GND | [B19](../../../functional_block_programming_reset/example/example_0034/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
