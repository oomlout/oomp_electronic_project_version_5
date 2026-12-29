<!-- atlas-category:start -->
# Reset bias resistor · Qwiic LED Stick

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0108 · 4eefaa

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_led_stick_qwiic_led_stick_current/README.md) · [Board pattern](../../../board_pattern_lighting_addressable_led/example/example_0018/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_led_stick_qwiic_led_stick_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 4.7k | 1 → ~{RST}, 2 → 3.3V | Reset connected to 3.3V | [B13](../../../functional_block_programming_reset_bias/example/example_0107/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
