<!-- atlas-category:start -->
# Reset bias resistor · SparkFun Fingerprint Sensor - FPC2534 (Qwiic)

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0334 · eea23a

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_fingerprint_sensor_fpc2534_spark_fun_qwiic_fingerprint_sensor_fpc2534_current/README.md) · [Board pattern](../../../board_pattern_interface_i2c/example/example_0019/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_fingerprint_sensor_fpc2534_spark_fun_qwiic_fingerprint_sensor_fpc2534_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10k | 1 → ~{RST}, 2 → 3.3V | Reset connected to 3.3V | [B9](../../../functional_block_analog_rail_bias/example/example_2028/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
