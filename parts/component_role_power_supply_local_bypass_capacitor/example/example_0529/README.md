<!-- atlas-category:start -->
# Local bypass capacitor · Micro Mod Environmental

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0529 · 92a57e

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_environmental_sensor_function_board_micro_mod_environmental_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_multi_parameter/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_environmental_sensor_function_board_micro_mod_environmental_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C4 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VDD on 3.3V | [B5](../../../functional_block_sensor_environmental_shtc3/example/example_0004/README.md) |
| C2 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U5 at VDD on 3.3V | [B6](../../../functional_block_sensor_environmental_stc31/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
