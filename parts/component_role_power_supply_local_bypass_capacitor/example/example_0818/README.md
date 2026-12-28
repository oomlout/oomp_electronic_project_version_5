<!-- atlas-category:start -->
# Local bypass capacitor · sparkfun 9dof razor imu

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0818 · e43454

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_9_dof_razor_imu_sparkfun_9dof_razor_imu_current/README.md) · [Board pattern](../../../board_pattern_data_logger_inertial/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_9_dof_razor_imu_sparkfun_9dof_razor_imu_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C11 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U4 at VDDIO on 3.3V | [B7](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0010/README.md) |
| C7 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VDDIO on 3.3V | [B7](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0010/README.md) |
| C5 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VDD on 3.3V | [B9](../../../functional_block_sensor_motion_mpu9250/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
