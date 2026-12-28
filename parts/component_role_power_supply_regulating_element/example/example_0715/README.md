<!-- atlas-category:start -->
# Regulating element · Adafruit 2.4in TFT Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0715 · e177d4

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_2_4_tft_feather_wing_pcb_adafruit_2_4in_tft_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_display_shield_spi/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_2_4_tft_feather_wing_pcb_adafruit_2_4in_tft_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | AP2127K-3.3 | 1 → 3.3V, 2 → GND, 3 → TFT_RST, 5 → TSC_PWR | Primary device in power supply/linear regulator/ap2127 | [B7](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0024/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
