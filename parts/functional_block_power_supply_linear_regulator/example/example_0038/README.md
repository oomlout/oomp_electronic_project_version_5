<!-- block-examples:start -->
# Linear regulator · AP7361C-33 · Example 38

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_01de2e

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun RTK EVK · 01de2e](../../../oomp_project_github_sparkfun_spark_fun_rtk_evk_spark_fun_rtk_evk_current/README.md#inside-the-board) | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=01de2e&block=B11) | layout_001 | U12, C61, C59, C60 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 01de2e B11">](circuit.svg)

Diagram from 01de2e · B11. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 01de2e | U12 · IN | Input bypass · C59 2.2uF · 5V to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=01de2e&block=B11) |
| 01de2e | U12 · OUT | Output bypass · C60 2.2uF · 3.3V_SW2 to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=01de2e&block=B11) |
| 01de2e | U12 · OUT | Output bypass · C61 0.1uF · 3.3V_SW2 to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=01de2e&block=B11) |

## Components

AP7361C-33, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad)

First listed board · [01de2e analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_rtk_evk_spark_fun_rtk_evk_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_01de2e`
<!-- block-examples:end -->
