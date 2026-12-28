<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 11

[functional_block_power_supply_linear_regulator_mic5205](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_76a106

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Mini Gen · 76a106](../../../oomp_project_github_sparkfun_mini_gen_spark_fun_mini_gen_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76a106&block=B4) | layout_001 | U2, C3, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 76a106 B4">](circuit.svg)

Diagram from 76a106 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 76a106 | U2 · IN | Input bypass · C1 10uF · VIN to DGND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76a106&block=B4) |
| 76a106 | U2 · OUT | Output bypass · C2 10uF · VCC to DGND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76a106&block=B4) |
| 76a106 | U2 · OUT | Output bypass · C3 0.1uF · VCC to DGND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=76a106&block=B4) |

## Components

3.3V, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), 10uF, 10uF

First listed board · [76a106 analysis](../../../../parts/oomp_project_github_sparkfun_mini_gen_spark_fun_mini_gen_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5205_sparkfun_spar_76a106`
<!-- block-examples:end -->
