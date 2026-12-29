<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit VL6180 Time of Flight Sensor

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0610 · f81140

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_vl6180_x_to_f_distance_sensor_pcb_adafruit_vl6180_time_of_flight_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_distance_time_of_flight/example/example_0021/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_vl6180_x_to_f_distance_sensor_pcb_adafruit_vl6180_time_of_flight_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C5 | 10uF | 1 → 2.8V, 2 → GND | Recorded association with U3 at OUT on 2.8V | [B5](../../../functional_block_power_supply_linear_regulator_lp5907/example/example_0005/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
