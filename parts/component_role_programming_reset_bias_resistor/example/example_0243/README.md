<!-- atlas-category:start -->
# Reset bias resistor · Spark Fun Tensor Flow Ambiq Apollo3

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0243 · ab76dc

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_edge_spark_fun_tensor_flow_ambiq_apollo3_current/README.md) · [Board pattern](../../../board_pattern_controller_machine_learning/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_edge_spark_fun_tensor_flow_ambiq_apollo3_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R27 | 100k | 1 → AMBIQ_!RST, 2 → VDD | Reset connected to VDD | [B16](../../../functional_block_analog_rail_bias/example/example_1672/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
