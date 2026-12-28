<!-- block-examples:start -->
# Microcontroller · ATmega328P-A · Example 8

[functional_block_controller_microcontroller_atmega328](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · hanqaqa / hanq_10a0b7

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [ATmega328P Arduino Nano · 10a0b7](../../../oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_nano_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=10a0b7&block=B5) | layout_001 | U1, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 10a0b7 B5">](circuit.svg)

Diagram from 10a0b7 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 10a0b7 | U1 · VCC | Local bypass · C5 100n · +5V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=10a0b7&block=B5) |
| 10a0b7 | U1 · AVCC | Local bypass · C7 100n · +5V to GND (inferred, 1.91 mm) | [B17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=10a0b7&block=B17) |

## Components

ATmega328P-A, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad)

First listed board · [10a0b7 analysis](../../../../parts/oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_nano_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_atmega328_hanqaqa_hanq_10a0b7`
<!-- block-examples:end -->
