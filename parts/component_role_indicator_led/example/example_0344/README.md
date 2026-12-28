<!-- atlas-category:start -->
# Indicator LED · Spark Fun Gainer PSo C Dev Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0344 · 5fa4ef

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_gainer_pso_c_development_board_spark_fun_gainer_pso_c_dev_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_psoc/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_gainer_pso_c_development_board_spark_fun_gainer_pso_c_dev_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| LED1 | Power | A → N$4, C → GND | Two-terminal LED in an indicator circuit | [B2](../../../functional_block_indicator_status_power/example/example_0235/README.md) |
| LED2 | LED1206 | A → N$10, C → GND | Two-terminal LED in an indicator circuit | [B1](../../../functional_block_indicator_activity/example/example_0576/README.md) |
| LED3 | TX | A → N$1, C → N$17 | Two-terminal LED in an indicator circuit | [B4](../../../functional_block_indicator_activity/example/example_0578/README.md) |
| LED4 | RX | A → N$5, C → N$7 | Two-terminal LED in an indicator circuit | [B3](../../../functional_block_indicator_activity/example/example_0577/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
