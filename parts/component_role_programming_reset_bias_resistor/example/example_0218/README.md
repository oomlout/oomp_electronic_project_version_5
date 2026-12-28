<!-- atlas-category:start -->
# Reset bias resistor · Spark Fun Servo Trigger

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0218 · 9c99c2

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_servo_trigger_spark_fun_servo_trigger_current/README.md) · [Board pattern](../../../board_pattern_servo_controller/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_servo_trigger_spark_fun_servo_trigger_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 10K | 1 → RESET, 2 → VCC | Reset connected to VCC | [B14](../../../functional_block_programming_reset_bias/example/example_0140/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
