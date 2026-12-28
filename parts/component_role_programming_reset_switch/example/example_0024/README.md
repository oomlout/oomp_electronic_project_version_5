<!-- atlas-category:start -->
# Reset switch · ATSAMD09 D14 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0024 · 14b339

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_adafruit_adafruit_samd09_breakout_pcb_atsamd09_d14_breakout_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_samd/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_samd09_breakout_pcb_atsamd09_d14_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SW1 | KMR2 | A → GND, B → ~{RESET}, A' → GND, B' → ~{RESET} | Switch connects reset to GND | [B10](../../../functional_block_programming_reset/example/example_0007/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
