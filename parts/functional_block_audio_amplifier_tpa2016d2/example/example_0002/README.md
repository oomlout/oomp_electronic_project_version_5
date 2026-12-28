<!-- block-examples:start -->
# Amplifier · TPA2016D2RTJ · Example 2

[functional_block_audio_amplifier_tpa2016d2](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_7b2a26

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Lily Pad MP3a · 7b2a26](../../../oomp_project_github_sparkfun_lily_pad_mp3_player_lily_pad_mp3a_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b2a26&block=B1) | layout_001 | U6, C26, C27, C28, C29, C22, C23 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 7b2a26 B1">](circuit.svg)

Diagram from 7b2a26 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 7b2a26 | U6 · AVDD | Local bypass · C22 10uF · VBATT_SW to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b2a26&block=B1) |
| 7b2a26 | U6 · AVDD | Local bypass · C23 0.1uF · VBATT_SW to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b2a26&block=B1) |

## Components

TPA2016D2RTJ, [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), 10uF, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad)

First listed board · [7b2a26 analysis](../../../../parts/oomp_project_github_sparkfun_lily_pad_mp3_player_lily_pad_mp3a_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_audio_amplifier_tpa2016d2_sparkfun_spar_7b2a26`
<!-- block-examples:end -->
