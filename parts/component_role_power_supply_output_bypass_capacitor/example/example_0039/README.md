<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit 1.27 128x96 RGB OLED

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0039 · 11b53a

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_1_27inch_color_oled_breakout_pcb_adafruit_1_27_128x96_rgb_oled_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_1_27inch_color_oled_breakout_pcb_adafruit_1_27_128x96_rgb_oled_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 1.0uF | 1 → GND, 2 → 3.3V | Recorded association with U2 at OUT on 3.3V | [B4](../../../functional_block_power_supply_linear_regulator_mic5225/example/example_0004/README.md) |
| C9 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at OUT on 3.3V | [B4](../../../functional_block_power_supply_linear_regulator_mic5225/example/example_0004/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
