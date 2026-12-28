<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Qwiic Soil Moisture Sensor

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0659 · c89b5c

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_zio_qwiic_soil_moisture_sensor_spark_fun_qwiic_soil_moisture_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0271/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_zio_qwiic_soil_moisture_sensor_spark_fun_qwiic_soil_moisture_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 1.5K ±1% | 1 → +3V3, 2 → Net-(D1-Pad+) | Only D1 and R3 share Net-(D1-Pad+) | [B4](../../../functional_block_indicator_status_power/example/example_0327/README.md) |
| R6 | 1.5K ±1% | 1 → LED, 2 → Net-(D2-Pad+) | Only D2 and R6 share Net-(D2-Pad+) | [B3](../../../functional_block_indicator_activity/example/example_0850/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
