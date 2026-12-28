<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun u blox SAM M10 Q

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0760 · e972c7

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_u_blox_sam_m10_q_spark_fun_u_blox_sam_m10_q_current/README.md) · [Board pattern](../../../board_pattern_gnss_i2c_uart/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_u_blox_sam_m10_q_spark_fun_u_blox_sam_m10_q_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 2.2k | 1 → Net-(D1-PadA), 2 → Net-(PPSLED0-Pad1) | Only D1 and R1 share Net-(D1-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0921/README.md) |
| R3 | 1k | 1 → Net-(D3-PadA), 2 → Net-(PWRLED0-Pad1) | Only D3 and R3 share Net-(D3-PadA) | [B4](../../../functional_block_indicator_status_power/example/example_0362/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
