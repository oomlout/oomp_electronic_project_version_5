<!-- atlas-category:start -->
# Regulating element · Color LCD Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0118 · 252661

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_color_lcdshield_color_lcd_shield_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_color_lcdshield_color_lcd_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | MC34063SMD | 1 → Net-(U1-SWC), 2 → GND, 3 → Net-(U1-TC), 4 → GND, 5 → Net-(U1-COMP), 6 → 5V, 7 → Net-(U1-SEN), 8 → Net-(U1-DVR) | Primary device in power supply/switching converter/boost/mc34063 | [B1](../../../functional_block_power_supply_switching_converter_boost_mc34063/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
