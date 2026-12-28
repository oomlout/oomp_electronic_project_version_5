<!-- block-examples:start -->
# Linear regulator · XC6222B331MR-G · Example 2

[functional_block_power_supply_linear_regulator_xc6222](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_01de2e_b13

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun RTK EVK · 01de2e](../../../oomp_project_github_sparkfun_spark_fun_rtk_evk_spark_fun_rtk_evk_current/README.md#inside-the-board) | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=01de2e&block=B13) | layout_001 | U6, C15, C17, C14 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 01de2e B13">](circuit.svg)

Diagram from 01de2e · B13. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 01de2e | U6 · IN | Input bypass · C17 0.1uF · 5V to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=01de2e&block=B13) |
| 01de2e | U6 · OUT | Output bypass · C14 2.2uF · 3.3V to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=01de2e&block=B13) |
| 01de2e | U6 · OUT | Output bypass · C15 0.1uF · 3.3V to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=01de2e&block=B13) |

## Components

XC6222B331MR-G, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad)

First listed board · [01de2e analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_rtk_evk_spark_fun_rtk_evk_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_xc6222_sparkfun_spar_01de2e_b13`
<!-- block-examples:end -->
