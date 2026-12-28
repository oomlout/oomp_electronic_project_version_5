<!-- block-examples:start -->
# Linear regulator · MIC5323-3.3 · Example 77

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_68b822

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [wavtrigger · 68b822](../../../oomp_project_github_sparkfun_wav_trigger_wavtrigger_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=68b822&block=B4) | layout_001 | U2, C2, C5 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 68b822 B4">](circuit.svg)

Diagram from 68b822 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 68b822 | U2 · IN | Input bypass · C2 10uF · +5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=68b822&block=B4) |
| 68b822 | U2 · OUT | Output bypass · C5 2.2uF · VCC to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=68b822&block=B4) |

## Components

MIC5323-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_2_2_micro_farad](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad)

First listed board · [68b822 analysis](../../../../parts/oomp_project_github_sparkfun_wav_trigger_wavtrigger_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_68b822`
<!-- block-examples:end -->
