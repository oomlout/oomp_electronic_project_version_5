<!-- atlas-category:start -->
# Input bypass capacitor · Adafruit Grayscale 1.5 inch 128x128 OLED

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0176 · 480c7c

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_adafruit_adafruit_grayscale_1_5_inch_128x128_oled_pcb_adafruit_grayscale_1_5_inch_128x128_oled_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi_i2c/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_grayscale_1_5_inch_128x128_oled_pcb_adafruit_grayscale_1_5_inch_128x128_oled_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 10uF | 1 → VCC, 2 → GND | Recorded association with U2 at IN on VCC | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0027/README.md) |
| C7 | 10uF | 1 → VCC, 2 → GND | Inferred association with U3 at VIN on VCC | [B2](../../../functional_block_power_supply_switching_converter_boost/example/example_0003/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
