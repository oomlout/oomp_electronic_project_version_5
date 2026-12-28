<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Thing Plus NORA W306

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0819 · fc9a1c

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_nora_w306_spark_fun_thing_plus_nora_w306_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_nora_w306/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_nora_w306_spark_fun_thing_plus_nora_w306_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 4.7k | 1 → V_USB, 2 → Net-(D1-PadA) | Only D1 and R3 share Net-(D1-PadA) | [B7](../../../functional_block_indicator_activity/example/example_0973/README.md) |
| R4 | 4.7k | 1 → Net-(JP2-Pad2), 2 → Net-(D3-PadA) | Only D3 and R4 share Net-(D3-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0972/README.md) |
| R2 | 4.7k | 1 → Net-(LED0-Pad2), 2 → Net-(D4-PadA) | Only D4 and R2 share Net-(D4-PadA) | [B6](../../../functional_block_indicator_status_power/example/example_0368/README.md) |
| R2 | 4.7k | 1 → Net-(LED0-Pad2), 2 → Net-(D4-PadA) | Only LED0 and R2 share Net-(LED0-Pad2) | [B6](../../../functional_block_indicator_status_power/example/example_0368/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
