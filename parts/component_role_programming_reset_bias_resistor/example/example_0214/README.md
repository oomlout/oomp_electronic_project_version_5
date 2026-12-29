<!-- atlas-category:start -->
# Reset bias resistor · Spark Fun Pi AVR Programmer HAT

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0214 · 9abf7d

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_pi_avr_programmer_hat_spark_fun_pi_avr_programmer_hat_current/README.md) · [Board pattern](../../../board_pattern_programming_isp/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_pi_avr_programmer_hat_spark_fun_pi_avr_programmer_hat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R10 | 10k | 1 → 3.3V, 2 → RST | Reset connected to 3.3V | [B2](../../../functional_block_level_translation_bus_channel/example/example_0008/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
