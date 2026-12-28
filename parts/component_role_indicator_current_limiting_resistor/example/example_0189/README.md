<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun open Scale

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0189 · 3bf145

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_open_scale_spark_fun_open_scale_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_load_cell/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_open_scale_spark_fun_open_scale_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R13 | 1K | 1 → Net-(D1-PadA), 2 → 5V | Only D1 and R13 share Net-(D1-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0486/README.md) |
| R15 | 1K | 1 → Net-(D2-PadA), 2 → 5V | Only D2 and R15 share Net-(D2-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0485/README.md) |
| R5 | 1K | 1 → Net-(D3-PadA), 2 → D13 | Only D3 and R5 share Net-(D3-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0484/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
