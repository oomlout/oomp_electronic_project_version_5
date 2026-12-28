<!-- atlas-category:start -->
# Input bypass capacitor · 1.81 Grayscale OLED Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0365 · a1c558

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_flexible_grayscale_oled_1_81_grayscale_oled_breakout_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0026/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_flexible_grayscale_oled_1_81_grayscale_oled_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C8 | 1.0uF | 1 → VIN, 2 → GND | Recorded association with U2 at IN on VIN | [B3](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0087/README.md) |
| C1 | 1.0uF | 1 → VIN, 2 → GND | Inferred association with U1 at VIN on VIN | [B1](../../../functional_block_power_supply_switching_converter_boost/example/example_0014/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
