<!-- atlas-category:start -->
# Reset switch · Adafruit Metro RP2040

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0175 · 89d7b0

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_rp2040_pcb_adafruit_metro_rp2040_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_rp2040_pcb_adafruit_metro_rp2040_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SW2 | SW_RA | 1 → GND, 2 → ~{RESET}, MT1 → GND, MT2 → GND | Switch connects reset to GND | [B34](../../../functional_block_input_switch/example/example_0229/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
