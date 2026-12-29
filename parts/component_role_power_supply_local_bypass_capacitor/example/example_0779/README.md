<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Auto p HAT

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0779 · d9aa4c

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_auto_p_hat_spark_fun_auto_p_hat_current/README.md) · [Board pattern](../../../board_pattern_controller_robotics/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_auto_p_hat_spark_fun_auto_p_hat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U4 at VCC on 3.3V | [B6](../../../functional_block_controller_microcontroller_attiny84/example/example_0009/README.md) |
| C8 | 0.1uF | 1 → 5V, 2 → GND | Recorded association with U1 at VDD on 5V | [B9](../../../functional_block_drive_pwm_pca9685/example/example_0006/README.md) |
| C13 | 0.1uF | 1 → 1.8V, 2 → GND | Inferred association with U7 at VDD on 1.8V | [B11](../../../functional_block_sensor_motion_icm20948/example/example_0004/README.md) |
| C14 | 1.0uF | 1 → 1.8V, 2 → GND | Recorded association with U7 at VDDIO on 1.8V | [B11](../../../functional_block_sensor_motion_icm20948/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
