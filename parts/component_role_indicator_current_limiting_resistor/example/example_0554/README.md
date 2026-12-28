<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Tensor Flow Ambiq Apollo3

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0554 · ab76dc

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_edge_spark_fun_tensor_flow_ambiq_apollo3_current/README.md) · [Board pattern](../../../board_pattern_controller_machine_learning/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_edge_spark_fun_tensor_flow_ambiq_apollo3_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 1k | 1 → N$6, 2 → LED_RED | Only D3 and R5 share N$6 | [B5](../../../functional_block_indicator_activity/example/example_0784/README.md) |
| R6 | 1k | 1 → N$5, 2 → LED_BLUE | Only D4 and R6 share N$5 | [B3](../../../functional_block_indicator_activity/example/example_0782/README.md) |
| R7 | 1k | 1 → N$7, 2 → LED_YELLOW | Only D5 and R7 share N$7 | [B6](../../../functional_block_indicator_activity/example/example_0785/README.md) |
| R8 | 1k | 1 → N$8, 2 → LED_GREEN | Only D6 and R8 share N$8 | [B4](../../../functional_block_indicator_activity/example/example_0783/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
