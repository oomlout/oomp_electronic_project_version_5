<!-- atlas-category:start -->
# Reset bias resistor · Adafruit 2.2in TFT HAT

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0315 · dc5d6d

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_tft_2_2_inch_hat_pcb_adafruit_2_2in_tft_hat_current/README.md) · [Board pattern](../../../board_pattern_display_shield_spi/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_tft_2_2_inch_hat_pcb_adafruit_2_2in_tft_hat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 10K | 1 → TFT_RST, 2 → 3.3V | Reset connected to 3.3V | [B3](../../../functional_block_programming_reset/example/example_0081/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
