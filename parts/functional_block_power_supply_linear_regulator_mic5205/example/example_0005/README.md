<!-- block-examples:start -->
# Linear regulator · MIC5205 · Example 5

[functional_block_power_supply_linear_regulator_mic5205](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_43bf0b

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Sparkfun Mi P Pro Mini Pack · 43bf0b](../../../oomp_project_github_sparkfun_mi_p_pro_mini_pack_sparkfun_mi_p_pro_mini_pack_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B6) | layout_001 | U2, C10, C13, C19 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 43bf0b B6">](circuit.svg)

Diagram from 43bf0b · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 43bf0b | U2 · IN | Input bypass · C19 10uF · VIN to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B6) |
| 43bf0b | U2 · OUT | Output bypass · C10 0.1uF · VCC to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B6) |
| 43bf0b | U2 · OUT | Output bypass · C13 10uF · VCC to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B6) |

## Components

MIC5205, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad)

First listed board · [43bf0b analysis](../../../../parts/oomp_project_github_sparkfun_mi_p_pro_mini_pack_sparkfun_mi_p_pro_mini_pack_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5205_sparkfun_spar_43bf0b`
<!-- block-examples:end -->
