<!-- atlas-category:start -->
# Local bypass capacitor · SparkFun Qwiic ADXL313

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0900 · fa6d88

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_adxl313_spark_fun_qwiic_adxl313_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_acceleration/example/example_0031/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_adxl313_spark_fun_qwiic_adxl313_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 10uF | A → Net-(C2-+), C → GND | Recorded association with U1 at VDD on Net-(C2-+) | [B2](../../../functional_block_sensor_motion_accelerometer_adxl313/example/example_0001/README.md) |
| C4 | 0.1uF | 1 → Net-(C2-+), 2 → GND | Recorded association with U1 at VDD on Net-(C2-+) | [B2](../../../functional_block_sensor_motion_accelerometer_adxl313/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
