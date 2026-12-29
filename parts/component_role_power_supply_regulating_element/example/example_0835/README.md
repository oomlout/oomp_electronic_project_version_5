<!-- atlas-category:start -->
# Regulating element · RPi-Display_Bplus_v10

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0835 · 1c2138

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_watterott_rpi_display_rpi_display_bplus_current/README.md) · [Board pattern](../../../board_pattern_display_tft/example/example_0044/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_rpi_display_rpi_display_bplus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | TS5204-3V3 | 1 → +3V3, 2 → +5V, 3 → GND | Primary device in power supply/linear regulator/3 3 volt | [B6](../../../functional_block_power_supply_linear_regulator_3_3_volt/example/example_0006/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
