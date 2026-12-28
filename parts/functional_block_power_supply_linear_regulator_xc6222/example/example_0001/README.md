<!-- block-examples:start -->
# Linear regulator · XC6222B331MR-G · Example 1

[functional_block_power_supply_linear_regulator_xc6222](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_01de2e

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun RTK EVK · 01de2e](../../../oomp_project_github_sparkfun_spark_fun_rtk_evk_spark_fun_rtk_evk_current/README.md#inside-the-board) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=01de2e&block=B12) | layout_001 | U3, C7, C6, C8, C9 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 01de2e B12">](circuit.svg)

Diagram from 01de2e · B12. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 01de2e | U3 · IN | Input bypass · C8 2.2uF · 5V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=01de2e&block=B12) |
| 01de2e | U3 · IN | Input bypass · C9 2.2uF · 5V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=01de2e&block=B12) |
| 01de2e | U3 · OUT | Output bypass · C6 2.2uF · 3.3V_SW to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=01de2e&block=B12) |
| 01de2e | U3 · OUT | Output bypass · C7 0.1uF · 3.3V_SW to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=01de2e&block=B12) |

## Components

XC6222B331MR-G, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad)

First listed board · [01de2e analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_rtk_evk_spark_fun_rtk_evk_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_xc6222_sparkfun_spar_01de2e`
<!-- block-examples:end -->
