<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Gainer PSo C Dev Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0307 · 5fa4ef

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_gainer_pso_c_development_board_spark_fun_gainer_pso_c_dev_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_psoc/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_gainer_pso_c_development_board_spark_fun_gainer_pso_c_dev_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 1K | 1 → N$4, 2 → 5V | Only LED1 and R1 share N$4 | [B2](../../../functional_block_indicator_status_power/example/example_0235/README.md) |
| R2 | 330 | 1 → N$10, 2 → N$9 | Only LED2 and R2 share N$10 | [B1](../../../functional_block_indicator_activity/example/example_0576/README.md) |
| R3 | 1K | 1 → N$1, 2 → 5V | Only LED3 and R3 share N$1 | [B4](../../../functional_block_indicator_activity/example/example_0578/README.md) |
| R4 | 1K | 1 → N$5, 2 → 5V | Only LED4 and R4 share N$5 | [B3](../../../functional_block_indicator_activity/example/example_0577/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
