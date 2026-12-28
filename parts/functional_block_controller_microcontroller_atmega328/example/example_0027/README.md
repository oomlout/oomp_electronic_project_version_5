<!-- block-examples:start -->
# Microcontroller · ATMEGA328P · Example 27

[functional_block_controller_microcontroller_atmega328](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_6b5ee6

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Red Bot · 6b5ee6](../../../oomp_project_github_sparkfun_red_bot_with_optical_encoder_red_bot_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b5ee6&block=B5) | layout_001 | U1, C2, C3 | proposed |
| [Red Bot · bef3a8](../../../oomp_project_github_sparkfun_red_bot_red_bot_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B5) | layout_001 | U1, C2, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 6b5ee6 B5">](circuit.svg)

Diagram from 6b5ee6 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 6b5ee6 | U1 · VCC | Local bypass · C2 0.1uF · 5V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b5ee6&block=B5) |
| 6b5ee6 | U1 · AVCC | Local bypass · C3 0.1uF · 5V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b5ee6&block=B5) |
| bef3a8 | U1 · VCC | Local bypass · C2 0.1uF · 5V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B5) |
| bef3a8 | U1 · AVCC | Local bypass · C3 0.1uF · 5V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B5) |

## Components

ATMEGA328P, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [6b5ee6 analysis](../../../../parts/oomp_project_github_sparkfun_red_bot_with_optical_encoder_red_bot_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_atmega328_sparkfun_spar_6b5ee6`
<!-- block-examples:end -->
