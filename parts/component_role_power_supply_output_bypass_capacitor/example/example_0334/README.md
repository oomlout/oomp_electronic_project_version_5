<!-- atlas-category:start -->
# Output bypass capacitor · Adafruit VL53L5CX Time-of-Flight Distance 8x8 Pixel Camera - STEMMA QT / Qwiic

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0334 · 8bb123

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_adafruit_adafruit_vl53_l5_cx_time_of_flight_pcb_adafruit_vl53_l5_cx_time_of_flight_rev_b_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_distance_time_of_flight/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_vl53_l5_cx_time_of_flight_pcb_adafruit_vl53_l5_cx_time_of_flight_rev_b_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C5 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U3 at OUT on 3.3V | [B6](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0017/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
