<!-- atlas-category:start -->
# Regulating element · Adafruit TFT 2.8in Resistive Touchshield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0300 · 5e9daf

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tft_2_8in_resistive_touchshield_current/README.md) · [Board pattern](../../../board_pattern_display_spi/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tft_2_8in_resistive_touchshield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | AP2127K-3.3 | 1 → +5V, 2 → GND, 3 → +5V, 5 → 3.3V | Primary device in power supply/linear regulator/ap2127 | [B5](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0011/README.md) |
| U2 | AP2127K-3.3 | 1 → 3.3V, 2 → GND, 3 → TFT_RST, 5 → TSC_PWR | Primary device in power supply/linear regulator/ap2127 | [B6](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0024/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
