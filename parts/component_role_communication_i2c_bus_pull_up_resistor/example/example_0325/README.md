<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun TMP102 Qwiic

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0325 · ae3aed

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_temperature_sensor_tmp102_qwiic_spark_fun_tmp102_qwiic_current/README.md) · [Board pattern](../../../board_pattern_sensor_temperature_contact/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_temperature_sensor_tmp102_qwiic_spark_fun_tmp102_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 4.7k | 1 → Net-(JP3-Pad3), 2 → SDA | Optional via JP3 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0267/README.md) |
| R2 | 4.7k | 1 → Net-(JP3-Pad1), 2 → SCL | Optional via JP3 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0267/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
