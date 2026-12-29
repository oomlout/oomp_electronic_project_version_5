<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun Qwiic Soil Moisture Sensor

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0388 · c89b5c

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_zio_qwiic_soil_moisture_sensor_spark_fun_qwiic_soil_moisture_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_moisture_soil/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_zio_qwiic_soil_moisture_sensor_spark_fun_qwiic_soil_moisture_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 4.7K ±1% | 1 → SCL/SCK, 2 → Net-(JP3-Pad3) | Optional via JP3 to +3V3. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0307/README.md) |
| R5 | 4.7K ±1% | 1 → SDA/MOSI, 2 → Net-(JP3-Pad1) | Optional via JP3 to +3V3. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0307/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
