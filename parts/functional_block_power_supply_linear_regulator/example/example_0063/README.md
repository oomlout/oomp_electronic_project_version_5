<!-- block-examples:start -->
# Linear regulator · 5V_REG · Example 63

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_47af0e_b2

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [PCM1803 A Breakout · 47af0e](../../../oomp_project_github_sparkfun_ad_stereo_converter_pcm1803_a_pcm1803_a_breakout_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B2) | layout_001 | U1, C1, C2, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 47af0e B2">](circuit.svg)

Diagram from 47af0e · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 47af0e | U1 · IN | Input bypass · C1 0.1uF · VCC to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B2) |
| 47af0e | U1 · IN | Input bypass · C2 10uF · VCC to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B2) |
| 47af0e | U1 · OUT | Output bypass · C5 10uF · 5V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B2) |

## Components

5V_REG, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad)

First listed board · [47af0e analysis](../../../../parts/oomp_project_github_sparkfun_ad_stereo_converter_pcm1803_a_pcm1803_a_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_47af0e_b2`
<!-- block-examples:end -->
