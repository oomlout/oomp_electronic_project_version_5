<!-- atlas-category:start -->
# Local bypass capacitor · Machine Learning MM Carrier

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0727 · c7b93c

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_machine_learning_carrier_machine_learning_mm_carrier_current/README.md) · [Board pattern](../../../board_pattern_carrier_micromod/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_machine_learning_carrier_machine_learning_mm_carrier_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C29 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U4 at VDD on 3.3V | [B8](../../../functional_block_sensor_motion_lis2dh12/example/example_0003/README.md) |
| C30 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U4 at VDD on 3.3V | [B8](../../../functional_block_sensor_motion_lis2dh12/example/example_0003/README.md) |
| C31 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U4 at VDD on 3.3V | [B8](../../../functional_block_sensor_motion_lis2dh12/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
