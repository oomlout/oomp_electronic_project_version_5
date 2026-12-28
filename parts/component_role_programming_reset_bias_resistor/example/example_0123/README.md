<!-- atlas-category:start -->
# Reset bias resistor · Adafruit Pi TFT Plus 3.5in

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0123 · 5838b1

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_tft_3_5_plus_pcb_adafruit_pi_tft_plus_3_5in_current/README.md) · [Board pattern](../../../board_pattern_display_spi/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_tft_3_5_plus_pcb_adafruit_pi_tft_plus_3_5in_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 10K | 1 → TFT_RST, 2 → 3.3V | Reset connected to 3.3V | [B6](../../../functional_block_analog_rail_bias/example/example_0257/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
