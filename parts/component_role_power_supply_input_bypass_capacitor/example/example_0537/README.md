<!-- atlas-category:start -->
# Input bypass capacitor · SparkFun Fingerprint Sensor - FPC2534 (Qwiic)

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0537 · eea23a

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_fingerprint_sensor_fpc2534_spark_fun_qwiic_fingerprint_sensor_fpc2534_current/README.md) · [Board pattern](../../../board_pattern_interface_i2c/example/example_0019/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_fingerprint_sensor_fpc2534_spark_fun_qwiic_fingerprint_sensor_fpc2534_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 10uF | 1 → VBUS, 2 → GND | Recorded association with U2 at VIN on VBUS | [B5](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0035/README.md) |
| C3 | 1.0uF | 1 → VBUS, 2 → GND | Recorded association with U2 at VIN on VBUS | [B5](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0035/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
