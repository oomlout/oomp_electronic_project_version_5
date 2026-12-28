<!-- block-examples:start -->
# Linear regulator · AP7347DQ-33W5-7K-3.3V · Example 50

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_2ba73a

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Main Board Double · 2ba73a](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_main_board_double_spark_fun_main_board_double_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ba73a&block=B9) | layout_001 | U4, C1, C2 | proposed |
| [Spark Fun Main Board Single · 6fc0aa](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_main_board_single_spark_fun_main_board_single_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6fc0aa&block=B9) | layout_001 | U4, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 2ba73a B9">](circuit.svg)

Diagram from 2ba73a · B9. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 2ba73a | U4 · IN | Input bypass · C2 1.0uF · VCC to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ba73a&block=B9) |
| 2ba73a | U4 · OUT | Output bypass · C1 1.0uF · 3.3V_QWIIC to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ba73a&block=B9) |
| 6fc0aa | U4 · IN | Input bypass · C2 1.0uF · VCC to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6fc0aa&block=B9) |
| 6fc0aa | U4 · OUT | Output bypass · C1 1.0uF · 3.3V_QWIIC to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6fc0aa&block=B9) |

## Components

AP7347DQ-33W5-7K-3.3V, [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [2ba73a analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_micro_mod_main_board_double_spark_fun_main_board_double_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_2ba73a`
<!-- block-examples:end -->
