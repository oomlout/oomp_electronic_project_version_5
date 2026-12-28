<!-- atlas-category:start -->
# Reset bias resistor · Adafruit 3.2in TFT 320x240

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0241 · aa4a21

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_3_2_tft_breakout_pcb_adafruit_3_2in_tft_320x240_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_parallel_spi/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_3_2_tft_breakout_pcb_adafruit_3_2in_tft_320x240_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 10K | 1 → LCD_RST_5V, 2 → VCC | Reset connected to VCC | [B1](../../../functional_block_programming_reset/example/example_0092/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
