<!-- atlas-category:start -->
# Local bypass capacitor · XRP Controller Beta

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0664 · b51eec

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_xrp_controller_xrp_controller_beta_current/README.md) · [Board pattern](../../../board_pattern_controller_robotics/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_xrp_controller_xrp_controller_beta_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U5 at VCC on 3.3V | [B5](../../../functional_block_drive_motor_drv8835/example/example_0002/README.md) |
| C2 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U6 at VCC on 3.3V | [B6](../../../functional_block_drive_motor_drv8835/example/example_0003/README.md) |
| C4 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U4 at VDDIO on 3.3V | [B7](../../../functional_block_sensor_motion_lsm6dsox/example/example_0005/README.md) |
| C6 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U4 at VDD on 3.3V | [B7](../../../functional_block_sensor_motion_lsm6dsox/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
