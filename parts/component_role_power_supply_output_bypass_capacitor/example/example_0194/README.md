<!-- atlas-category:start -->
# Output bypass capacitor · MQ138 Breakout easyC

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0194 · 4cec37

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_soldered_electronics_benzene_toluene_acetone_formaldehyde_sensor_mq138_breakout_with_easy_c_hardware_design_sensor_gas_mq138_easyc_current/README.md) · [Board pattern](../../../board_pattern_sensor_gas_volatile_organic_compounds/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_benzene_toluene_acetone_formaldehyde_sensor_mq138_breakout_with_easy_c_hardware_design_sensor_gas_mq138_easyc_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | CL10A226MPCNUBE | 1 → GND, 2 → 5V | Recorded association with U3 at VOUT on 5V | [B4](../../../functional_block_power_supply_switching_converter_boost_tps613222a/example/example_0002/README.md) |
| C2 | CL10A226MPCNUBE | 1 → GND, 2 → 5V | Recorded association with U3 at VOUT on 5V | [B4](../../../functional_block_power_supply_switching_converter_boost_tps613222a/example/example_0002/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
