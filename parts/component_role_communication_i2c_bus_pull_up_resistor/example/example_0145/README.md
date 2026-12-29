<!-- atlas-category:start -->
# I²C bus pull-up resistor · Capacitive Soil Moisture Sensor CY8CMBR3102

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0145 · 4dc7a7

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_capacitive_soil_moisture_sensor_cy8_cmbr3102_capacitive_soil_moisture_cy8cmbr3102_current/README.md) · [Board pattern](../../../board_pattern_sensor_moisture_soil/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_capacitive_soil_moisture_sensor_cy8_cmbr3102_capacitive_soil_moisture_cy8cmbr3102_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 2.2k | 1 → Net-(JP2-C), 2 → SCL | Optional via JP2 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0179/README.md) |
| R3 | 2.2k | 1 → Net-(JP2-A), 2 → SDA | Optional via JP2 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0179/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
