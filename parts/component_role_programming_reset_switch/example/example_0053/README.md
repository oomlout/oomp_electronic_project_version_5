<!-- atlas-category:start -->
# Reset switch · Adafruit Trinket 5 V micro USB

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0053 · 29a3fd

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_adafruit_adafruit_trinket_pcb_adafruit_trinket_5_v_micro_usb_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_trinket_pcb_adafruit_trinket_5_v_micro_usb_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| Q1 | reset | A → RESET, B → GND, A' → RESET, B' → GND | Switch connects reset to GND | [B12](../../../functional_block_programming_reset/example/example_0060/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
