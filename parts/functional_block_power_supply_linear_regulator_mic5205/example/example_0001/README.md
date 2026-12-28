<!-- block-examples:start -->
# Linear regulator · MIC5205 · Example 1

[functional_block_power_supply_linear_regulator_mic5205](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_239f55

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [I2 C Breakout Block · 239f55](../../../oomp_project_github_sparkfun_edison_i2_c_breakout_block_i2_c_breakout_block_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=239f55&block=B1) | layout_001 | U1, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 239f55 B1">](circuit.svg)

Diagram from 239f55 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 239f55 | U1 · IN | Input bypass · C3 10uF · VSYS to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=239f55&block=B1) |
| 239f55 | U1 · OUT | Output bypass · C4 10uF · 3.3V-REGULATED to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=239f55&block=B1) |

## Components

MIC5205, [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad)

First listed board · [239f55 analysis](../../../../parts/oomp_project_github_sparkfun_edison_i2_c_breakout_block_i2_c_breakout_block_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5205_sparkfun_spar_239f55`
<!-- block-examples:end -->
