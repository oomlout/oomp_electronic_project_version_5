<!-- atlas-category:start -->
# Output bypass capacitor · LCD TFT Breakout 1in8 128x160

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0314 · 82a1da

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_lcd_tft_breakout_1in8_128x160_lcd_tft_breakout_1in8_128x160_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0024/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lcd_tft_breakout_1in8_128x160_lcd_tft_breakout_1in8_128x160_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 4.7uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at OUT on 3.3V | [B4](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0110/README.md) |
| C4 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at OUT on 3.3V | [B4](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0110/README.md) |
| C5 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at OUT on 3.3V | [B4](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0110/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
