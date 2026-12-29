<!-- atlas-category:start -->
# LED current-limiting resistor · XRP Controller Beta

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0591 · b51eec

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_xrp_controller_xrp_controller_beta_current/README.md) · [Board pattern](../../../board_pattern_controller_robotics/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_xrp_controller_xrp_controller_beta_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R8 | 4.7k | 1 → Net-(R8-Pad1), 2 → Net-(D1-PadC) | Only D1 and R8 share Net-(D1-PadC) | [B3](../../../functional_block_indicator_status_power/example/example_0309/README.md) |
| R20 | 10k | 1 → Net-(MOT_PWR0-Pad2), 2 → Net-(D2-PadC) | Only D2 and R20 share Net-(D2-PadC) | [B4](../../../functional_block_indicator_status_power/example/example_0310/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
