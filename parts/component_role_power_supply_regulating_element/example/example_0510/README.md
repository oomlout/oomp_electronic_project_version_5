<!-- atlas-category:start -->
# Regulating element · 1.81 Grayscale OLED Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0510 · a1c558

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_flexible_grayscale_oled_1_81_grayscale_oled_breakout_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0026/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_flexible_grayscale_oled_1_81_grayscale_oled_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | AP3012 | 1 → Net-(L1-2), 2 → GND, 3 → Net-(U1-FB), 4 → VIN, 5 → VIN | Primary device in power supply/switching converter/boost | [B1](../../../functional_block_power_supply_switching_converter_boost/example/example_0014/README.md) |
| U2 | 3.3V | 1 → VIN, 2 → GND, 3 → VIN, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112k | [B3](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0087/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
