<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit Color Newxie TFT Display

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0175 · 44c9bf

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_color_newxie_tft_display_pcb_adafruit_color_newxie_tft_display_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0016/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_color_newxie_tft_display_pcb_adafruit_color_newxie_tft_display_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at OUT on 3.3V | [B4](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0007/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
