<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit 2.7in Tri Color e Ink Display with EYESPI

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0107 · 2b5c6e

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_7in_tri_color_e_ink_display_with_eyespi_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_7in_tri_color_e_ink_display_with_eyespi_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C15 | 10uF/16V | 1 → GND, 2 → 3.3V | Recorded association with U2 at OUT on 3.3V | [B3](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0012/README.md) |
| C21 | 10uF/16V | 1 → 3.3V, 2 → GND | Recorded association with U2 at OUT on 3.3V | [B3](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0012/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
