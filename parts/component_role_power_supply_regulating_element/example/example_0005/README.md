<!-- atlas-category:start -->
# Regulating element · Adafruit EYESPI 1.44 inch TFT Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0005 · 00b3fe

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_1_44_tft_breakout_pcb_adafruit_eyespi_1_44_inch_tft_breakout_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_1_44_tft_breakout_pcb_adafruit_eyespi_1_44_inch_tft_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | AP2127K-3.3 | 1 → VIN, 2 → GND, 3 → VIN, 5 → +3V3 | Primary device in power supply/linear regulator/ap2127 | [B3](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0009/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
