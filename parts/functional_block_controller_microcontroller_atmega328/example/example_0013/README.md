<!-- block-examples:start -->
# Microcontroller · ATMEGA328 · Example 13

[functional_block_controller_microcontroller_atmega328](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_32d0db

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Arduino Pro · 32d0db](../../../oomp_project_github_sparkfun_arduino_pro_328_arduino_pro_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B4) | layout_001 | U1, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 32d0db B4">](circuit.svg)

Diagram from 32d0db · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 32d0db | U1 · AVCC | Local bypass · C10 0.1uF · VCC to GND (inferred, 2.73 mm) | [B20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B20) |
| 32d0db | U1 · VCC | Local bypass · C3 0.1uF · VCC to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B4) |

## Components

ATMEGA328, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad)

First listed board · [32d0db analysis](../../../../parts/oomp_project_github_sparkfun_arduino_pro_328_arduino_pro_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_atmega328_sparkfun_spar_32d0db`
<!-- block-examples:end -->
