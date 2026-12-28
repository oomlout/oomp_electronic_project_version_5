<!-- atlas-category:start -->
# LED current-limiting resistor · Lily Pad Simblee

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0003 · 00c071

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_lily_pad_simblee_lily_pad_simblee_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_simblee/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_lily_pad_simblee_lily_pad_simblee_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 330 | 1 → Net-(D2-PadA), 2 → Net-(U3-P0.13) | Only D2 and R1 share Net-(D2-PadA) | [B6](../../../functional_block_indicator_activity/example/example_0357/README.md) |
| R9 | 330 | 1 → STAT, 2 → Net-(D4-PadC) | Only D4 and R9 share Net-(D4-PadC) | [B2](../../../functional_block_indicator_status_charge/example/example_0015/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
