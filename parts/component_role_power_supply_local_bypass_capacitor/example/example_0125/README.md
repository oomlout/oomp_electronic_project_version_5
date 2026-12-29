<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun VL6180 Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0125 · 208b87

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_to_f_range_finder_breakout_vl6180_spark_fun_vl6180_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_distance_time_of_flight/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_to_f_range_finder_breakout_vl6180_spark_fun_vl6180_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 4.7uF | 1 → 2.8V, 2 → GND | Recorded association with U1 at AVDD on 2.8V | [B2](../../../functional_block_sensor_optical_vl6180/example/example_0001/README.md) |
| C2 | 0.1uF | 1 → 2.8V, 2 → GND | Recorded association with U1 at AVDD on 2.8V | [B2](../../../functional_block_sensor_optical_vl6180/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
