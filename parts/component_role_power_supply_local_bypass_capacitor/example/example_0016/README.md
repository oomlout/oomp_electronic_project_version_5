<!-- atlas-category:start -->
# Local bypass capacitor · LTR-507ALS Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0016 · 059356

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_soldered_electronics_digital_light_proximity_sensor_ltr_507_als_breakout_hardware_design_sensor_light_ltr507als_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_proximity/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_digital_light_proximity_sensor_ltr_507_als_breakout_hardware_design_sensor_light_ltr507als_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 4u7 | 1 → GND, 2 → 3V3 | Recorded association with U2 at VDD on 3V3 | [B6](../../../functional_block_sensor_optical_ltr507/example/example_0001/README.md) |
| C2 | 100n | 1 → GND, 2 → 3V3 | Recorded association with U2 at VDD on 3V3 | [B6](../../../functional_block_sensor_optical_ltr507/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
