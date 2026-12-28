<!-- atlas-category:start -->
# Local bypass capacitor · Zio Ultrasonic Distance Sensor

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0081 · 15a576

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_zio_qwiic_ultrasonic_distance_sensor_zio_ultrasonic_distance_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0029/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_zio_qwiic_ultrasonic_distance_sensor_zio_ultrasonic_distance_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 1uF ±10% 50V | 1 → GND, 2 → +3V3 | Recorded association with U5 at VCC on +3V3 | [B3](../../../functional_block_drive_ultrasonic/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
