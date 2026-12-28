<!-- atlas-category:start -->
# LED current-limiting resistor · sparkfun 9dof razor imu

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0744 · e43454

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_9_dof_razor_imu_sparkfun_9dof_razor_imu_current/README.md) · [Board pattern](../../../board_pattern_data_logger_inertial/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_9_dof_razor_imu_sparkfun_9dof_razor_imu_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 1k | 1 → CHG_LED, 2 → Net-(D2-PadC) | Only D2 and R5 share Net-(D2-PadC) | [B5](../../../functional_block_indicator_activity/example/example_0912/README.md) |
| R3 | 1k | 1 → Net-(D3-PadA), 2 → 3.3V | Only D3 and R3 share Net-(D3-PadA) | [B4](../../../functional_block_indicator_status_power/example/example_0342/README.md) |
| R9 | 1k | 1 → Net-(D4-PadA), 2 → D13 | Only D4 and R9 share Net-(D4-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0911/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
