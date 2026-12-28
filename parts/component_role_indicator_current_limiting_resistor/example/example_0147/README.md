<!-- atlas-category:start -->
# LED current-limiting resistor · u-blox NEO-F10N

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0147 · 3053ef

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_u_blox_neo_f10_n_ublox_neo_f10n_current/README.md) · [Board pattern](../../../board_pattern_communication_gnss/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_u_blox_neo_f10_n_ublox_neo_f10n_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 4.7k | 1 → Net-(JP2-A), 2 → Net-(D1-A) | Only D1 and R4 share Net-(D1-A) | [B4](../../../functional_block_indicator_status_power/example/example_0191/README.md) |
| R5 | 2.2k | 1 → Net-(JP3-A), 2 → Net-(D4-A) | Only D4 and R5 share Net-(D4-A) | [B5](../../../functional_block_indicator_activity/example/example_0448/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
