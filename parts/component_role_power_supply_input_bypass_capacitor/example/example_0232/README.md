<!-- atlas-category:start -->
# Input bypass capacitor · Spectacle Accelerometer Input Board

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0232 · 65bfe5

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_spectacle_accelerometer_input_board_spectacle_accelerometer_input_board_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_acceleration/example/example_0017/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spectacle_accelerometer_input_board_spectacle_accelerometer_input_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C5 | 2.2uF | 1 → VIN, 2 → GND | Recorded association with U2 at IN on VIN | [B5](../../../functional_block_power_supply_linear_regulator_mic520533/example/example_0006/README.md) |
| C6 | 0.1uF | 1 → VIN, 2 → GND | Recorded association with U2 at IN on VIN | [B5](../../../functional_block_power_supply_linear_regulator_mic520533/example/example_0006/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
