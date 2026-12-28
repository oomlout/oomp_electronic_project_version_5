<!-- atlas-category:start -->
# I²C bus pull-up resistor · SparkFun Fingerprint Sensor - FPC2534 (Qwiic)

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0447 · eea23a

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_fingerprint_sensor_fpc2534_spark_fun_qwiic_fingerprint_sensor_fpc2534_current/README.md) · [Board pattern](../../../board_pattern_interface_i2c/example/example_0019/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_fingerprint_sensor_fpc2534_spark_fun_qwiic_fingerprint_sensor_fpc2534_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R11 | 2.2k | 1 → SDA, 2 → Net-(JP4-C) | Optional via JP4 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0330/README.md) |
| R12 | 2.2k | 1 → SCL, 2 → Net-(JP4-A) | Optional via JP4 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0330/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
