<!-- atlas-category:start -->
# Reset switch · Metro M4 Express Air Lift

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0248 · c2218f

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_m4_express_air_lift_pcb_metro_m4_express_air_lift_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0014/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_m4_express_air_lift_pcb_metro_m4_express_air_lift_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| RESET0 | EVQQ 6mm | A → GND, B → ~{RESET}, A' → GND, B' → ~{RESET} | Switch connects reset to GND | [B37](../../../functional_block_input_switch/example/example_0332/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
