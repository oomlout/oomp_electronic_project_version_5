<!-- atlas-category:start -->
# LED current-limiting resistor · SparkFun Fingerprint Sensor - FPC2534 (Qwiic)

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0773 · eea23a

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_fingerprint_sensor_fpc2534_spark_fun_qwiic_fingerprint_sensor_fpc2534_current/README.md) · [Board pattern](../../../board_pattern_interface_i2c/example/example_0019/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_fingerprint_sensor_fpc2534_spark_fun_qwiic_fingerprint_sensor_fpc2534_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 4.7k | 1 → Net-(D1-A), 2 → Net-(JP1-A) | Only D1 and R3 share Net-(D1-A) | [B4](../../../functional_block_indicator_status_power/example/example_0347/README.md) |
| R10 | 1k | 1 → Net-(D2-A), 2 → GPIO1 | Only D2 and R10 share Net-(D2-A) | [B3](../../../functional_block_indicator_activity/example/example_0927/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
