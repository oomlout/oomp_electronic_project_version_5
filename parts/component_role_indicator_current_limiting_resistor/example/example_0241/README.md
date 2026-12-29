<!-- atlas-category:start -->
# LED current-limiting resistor · Capacitive Soil Moisture Sensor CY8CMBR3102

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0241 · 4dc7a7

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_capacitive_soil_moisture_sensor_cy8_cmbr3102_capacitive_soil_moisture_cy8cmbr3102_current/README.md) · [Board pattern](../../../board_pattern_sensor_moisture_soil/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_capacitive_soil_moisture_sensor_cy8_cmbr3102_capacitive_soil_moisture_cy8cmbr3102_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 4.7k | 1 → Net-(D1-A), 2 → Net-(JP1-A) | Only D1 and R1 share Net-(D1-A) | [B4](../../../functional_block_indicator_status_power/example/example_0213/README.md) |
| R7 | 2.2k | 1 → 3.3V, 2 → Net-(D2-A) | Only D2 and R7 share Net-(D2-A) | [B3](../../../functional_block_indicator_activity/example/example_0528/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
