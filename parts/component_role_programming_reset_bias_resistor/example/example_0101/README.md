<!-- atlas-category:start -->
# Reset bias resistor · Adafruit 1.54in e Ink Breakout with EYESPI

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0101 · 4b0ba4

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_1_54in_e_ink_breakout_with_eyespi_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0017/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_1_54in_e_ink_breakout_with_eyespi_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 100K | 1 → RESET, 2 → VIN | Reset connected to VIN | [B17](../../../functional_block_programming_reset_bias/example/example_0004/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
