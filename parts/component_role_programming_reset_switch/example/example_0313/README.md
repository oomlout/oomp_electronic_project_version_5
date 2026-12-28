<!-- atlas-category:start -->
# Reset switch · Adafruit Grand Central M4 Express

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0313 · f63960

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_adafruit_adafruit_grand_central_pcb_adafruit_grand_central_m4_express_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0019/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_grand_central_pcb_adafruit_grand_central_m4_express_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| RESET0 | EVQQ 6mm | A → GND, B → ~{RESET}, A' → GND, B' → ~{RESET} | Switch connects reset to GND | [B3](../../../functional_block_programming_reset/example/example_0094/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
