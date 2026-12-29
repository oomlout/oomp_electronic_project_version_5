<!-- atlas-category:start -->
# Output bypass capacitor · CO2-Ampel-Pro_v12

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0643 · b15559

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_carbon_dioxide/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C11 | 100n | 1 → GND, 2 → +3V3 | Recorded association with IC2 at VOUT on +3V3 | [B3](../../../functional_block_power_supply_linear_regulator_3_3_volt/example/example_0001/README.md) |
| C12 | 22u | 1 → GND, 2 → +3V3 | Recorded association with IC2 at VOUT on +3V3 | [B3](../../../functional_block_power_supply_linear_regulator_3_3_volt/example/example_0001/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
