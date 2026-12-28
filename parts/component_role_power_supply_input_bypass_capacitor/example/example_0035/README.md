<!-- atlas-category:start -->
# Input bypass capacitor · Adafruit 1.27 128x96 RGB OLED

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0035 · 11b53a

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_adafruit_adafruit_1_27inch_color_oled_breakout_pcb_adafruit_1_27_128x96_rgb_oled_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_1_27inch_color_oled_breakout_pcb_adafruit_1_27_128x96_rgb_oled_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C6 | 10uF | 1 → VIN, 2 → GND | Recorded association with U2 at IN on VIN | [B4](../../../functional_block_power_supply_linear_regulator_mic5225/example/example_0004/README.md) |
| C7 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U3 at VIN on 3.3V | [B3](../../../functional_block_power_supply_switching_converter_boost/example/example_0001/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
