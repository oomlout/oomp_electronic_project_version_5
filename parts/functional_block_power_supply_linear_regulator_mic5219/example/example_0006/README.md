<!-- block-examples:start -->
# Linear regulator · MIC5219 3.3V · Example 6

[functional_block_power_supply_linear_regulator_mic5219](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_6b5ee6

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Red Bot · 6b5ee6](../../../oomp_project_github_sparkfun_red_bot_with_optical_encoder_red_bot_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b5ee6&block=B7) | layout_001 | U4, C6, C8 | proposed |
| [Red Bot · bef3a8](../../../oomp_project_github_sparkfun_red_bot_red_bot_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B7) | layout_001 | U4, C6, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 6b5ee6 B7">](circuit.svg)

Diagram from 6b5ee6 · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 6b5ee6 | U4 · OUT | Output bypass · C6 0.1uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b5ee6&block=B7) |
| 6b5ee6 | U4 · OUT | Output bypass · C8 10uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b5ee6&block=B7) |
| bef3a8 | U4 · OUT | Output bypass · C6 0.1uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B7) |
| bef3a8 | U4 · OUT | Output bypass · C8 10uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B7) |

## Components

MIC5219 3.3V, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), 10uF

First listed board · [6b5ee6 analysis](../../../../parts/oomp_project_github_sparkfun_red_bot_with_optical_encoder_red_bot_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5219_sparkfun_spar_6b5ee6`
<!-- block-examples:end -->
