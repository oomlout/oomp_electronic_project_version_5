<!-- atlas-category:start -->
# Input bypass capacitor · Raspi Robot Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0020 · 089c8d

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_raspi_robot_raspi_robot_board_current/README.md) · [Board pattern](../../../board_pattern_driver/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_raspi_robot_raspi_robot_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 220uF | 1 → VIN, 2 → GND | Recorded association with IC2 at IN on VIN | [B1](../../../functional_block_power_supply_linear_regulator_lm2940/example/example_0001/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
