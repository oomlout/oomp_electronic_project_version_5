<!-- atlas-category:start -->
# Reset bias resistor · Spark Fun Qwiic To F Imager VL53 L5 CX Mini

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0316 · dc98a9

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_to_f_imager_vl53_l5_cx_mini_spark_fun_qwiic_to_f_imager_vl53_l5_cx_mini_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_distance_time_of_flight/example/example_0018/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_to_f_imager_vl53_l5_cx_mini_spark_fun_qwiic_to_f_imager_vl53_l5_cx_mini_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 47k | 1 → RST, 2 → GND | Reset connected to GND | [B6](../../../functional_block_analog_rail_bias/example/example_1964/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
