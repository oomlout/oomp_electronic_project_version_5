<!-- atlas-category:start -->
# Reset bias resistor · Adafruit Pi TFT 2.8inch Resistive PCB

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0160 · 6d2da6

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_tft_2_8_inch_display_pcb_adafruit_pi_tft_2_8inch_resistive_pcb_current/README.md) · [Board pattern](../../../board_pattern_display_shield_raspberry_pi/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_tft_2_8_inch_display_pcb_adafruit_pi_tft_2_8inch_resistive_pcb_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 10K | 1 → TFT_RST, 2 → VCC | Reset connected to VCC | [B1](../../../functional_block_programming_reset/example/example_0045/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
