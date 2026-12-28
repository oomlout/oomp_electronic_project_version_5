<!-- block-examples:start -->
# Linear regulator · AP7361C-33 · Example 51

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_2ba73a_b10

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Main Board Double · 2ba73a](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_main_board_double_spark_fun_main_board_double_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ba73a&block=B10) | layout_001 | U5, C5, C6, C8, C11 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 2ba73a B10">](circuit.svg)

Diagram from 2ba73a · B10. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 2ba73a | U5 · IN | Input bypass · C5 0.1uF · 5V_MEAS to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ba73a&block=B10) |
| 2ba73a | U5 · IN | Input bypass · C8 10uF · 5V_MEAS to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ba73a&block=B10) |
| 2ba73a | U5 · OUT | Output bypass · C11 4.7uF · 3V3_MEAS to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ba73a&block=B10) |
| 2ba73a | U5 · OUT | Output bypass · C6 10uF · 3V3_MEAS to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ba73a&block=B10) |

## Components

AP7361C-33, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_4_7_micro_farad](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad)

First listed board · [2ba73a analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_micro_mod_main_board_double_spark_fun_main_board_double_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_2ba73a_b10`
<!-- block-examples:end -->
