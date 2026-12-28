<!-- block-examples:start -->
# Linear regulator · SP6214 1.8V · Example 7

[functional_block_power_supply_linear_regulator_sp6214](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_7b2a26

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Lily Pad MP3a · 7b2a26](../../../oomp_project_github_sparkfun_lily_pad_mp3_player_lily_pad_mp3a_current/README.md#inside-the-board) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b2a26&block=B12) | layout_001 | U5, C8, C7 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 7b2a26 B12">](circuit.svg)

Diagram from 7b2a26 · B12. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 7b2a26 | U5 · OUT | Output bypass · C7 10uF · 1.8V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b2a26&block=B12) |
| 7b2a26 | U5 · OUT | Output bypass · C8 0.1uF · 1.8V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b2a26&block=B12) |

## Components

SP6214 1.8V, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad)

First listed board · [7b2a26 analysis](../../../../parts/oomp_project_github_sparkfun_lily_pad_mp3_player_lily_pad_mp3a_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sp6214_sparkfun_spar_7b2a26`
<!-- block-examples:end -->
