<!-- atlas-category:start -->
# Input bypass capacitor · Reference Station

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0407 · b441a6

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_reference_station_reference_station_current/README.md) · [Board pattern](../../../board_pattern_gnss_reference_station/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_reference_station_reference_station_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C8 | 2.2uF | 1 → 5V, 2 → GND | Recorded association with U3 at IN on 5V | [B9](../../../functional_block_power_supply_linear_regulator_xc6222/example/example_0007/README.md) |
| C9 | 2.2uF | 1 → 5V, 2 → GND | Recorded association with U3 at IN on 5V | [B9](../../../functional_block_power_supply_linear_regulator_xc6222/example/example_0007/README.md) |
| C17 | 0.1uF | 1 → 5V, 2 → GND | Recorded association with U6 at IN on 5V | [B10](../../../functional_block_power_supply_linear_regulator_xc6222/example/example_0008/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
