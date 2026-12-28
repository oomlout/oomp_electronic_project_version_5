<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit TMF8801 Time of Flight Sensor

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0691 · bd32da

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_tmf8801_time_of_flight_distance_sensor_pcb_adafruit_tmf8801_time_of_flight_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0257/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_tmf8801_time_of_flight_distance_sensor_pcb_adafruit_tmf8801_time_of_flight_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDD on 3.3V | [B6](../../../functional_block_sensor_optical_tmf8801/example/example_0001/README.md) |
| C2 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U2 at VDD on 3.3V | [B6](../../../functional_block_sensor_optical_tmf8801/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
