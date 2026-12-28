<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit 1.54in 240x240 TFT EYESPI

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0026 · 0b79b4

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_1_54_inch_240x240_tft_pcb_adafruit_1_54in_240x240_tft_eyespi_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_1_54_inch_240x240_tft_pcb_adafruit_1_54in_240x240_tft_eyespi_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 10uF | 1 → +3V3, 2 → GND | Recorded association with U2 at OUT on +3V3 | [B4](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0009/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
