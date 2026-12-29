<!-- atlas-category:start -->
# Input bypass capacitor · CO2-Ampel-Pro_v12

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0590 · b15559

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_carbon_dioxide/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 100n | 1 → GND, 2 → +5V | Recorded association with IC2 at VIN on +5V | [B3](../../../functional_block_power_supply_linear_regulator_3_3_volt/example/example_0001/README.md) |
| C9 | 22u | 1 → GND, 2 → +5V | Recorded association with IC2 at VIN on +5V | [B3](../../../functional_block_power_supply_linear_regulator_3_3_volt/example/example_0001/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
