<!-- atlas-category:start -->
# Output bypass capacitor · 9dof block

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0350 · 929288

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_edison_9_dof_block_9dof_block_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0013/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_edison_9_dof_block_9dof_block_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 10uF | 1 → 3.3V_LOCAL, 2 → GND | Recorded association with U4 at OUT on 3.3V_LOCAL | [B1](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0015/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
