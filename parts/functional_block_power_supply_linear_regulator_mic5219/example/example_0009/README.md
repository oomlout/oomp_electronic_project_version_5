<!-- block-examples:start -->
# Linear regulator · MIC5219-3.3 · Example 9

[functional_block_power_supply_linear_regulator_mic5219](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_ba2ca5

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [electric imp shield · ba2ca5](../../../oomp_project_github_sparkfun_electric_imp_shield_electric_imp_shield_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ba2ca5&block=B6) | layout_001 | U3, C3, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on ba2ca5 B6">](circuit.svg)

Diagram from ba2ca5 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| ba2ca5 | U3 · IN | Input bypass · C3 10uF · 5V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ba2ca5&block=B6) |
| ba2ca5 | U3 · OUT | Output bypass · C5 10uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ba2ca5&block=B6) |

## Components

MIC5219-3.3, 10uF, 10uF

First listed board · [ba2ca5 analysis](../../../../parts/oomp_project_github_sparkfun_electric_imp_shield_electric_imp_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5219_sparkfun_spar_ba2ca5`
<!-- block-examples:end -->
