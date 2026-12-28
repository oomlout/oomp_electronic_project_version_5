<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Tensor Flow Ambiq Apollo3

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0620 · ab76dc

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_edge_spark_fun_tensor_flow_ambiq_apollo3_current/README.md) · [Board pattern](../../../board_pattern_controller_machine_learning/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_edge_spark_fun_tensor_flow_ambiq_apollo3_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C20 | 0.1uF | 1 → VDD, 2 → GND | Recorded association with U2 at VDD on VDD | [B10](../../../functional_block_sensor_motion_lis2dh12/example/example_0002/README.md) |
| C21 | 10uF | 1 → VDD, 2 → GND | Recorded association with U2 at VDD on VDD | [B10](../../../functional_block_sensor_motion_lis2dh12/example/example_0002/README.md) |
| C4 | 10uF | 1 → VDD, 2 → GND | Recorded association with U2 at VDD on VDD | [B10](../../../functional_block_sensor_motion_lis2dh12/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
