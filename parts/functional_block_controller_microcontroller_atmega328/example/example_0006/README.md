<!-- block-examples:start -->
# Microcontroller · ATMEGA328P · Example 6

[functional_block_controller_microcontroller_atmega328](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_c07e74

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Metro Mini 328 STEMMA QT · c07e74](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_mini_328_stemma_qt_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c07e74&block=B6) | layout_001 | U2, C10, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c07e74 B6">](circuit.svg)

Diagram from c07e74 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c07e74 | U2 · VCC | Local bypass · C10 0.1uF · VCCIO to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c07e74&block=B6) |
| c07e74 | U2 · AVCC | Local bypass · C6 0.1uF · VCCIO to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c07e74&block=B6) |

## Components

ATMEGA328P, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [c07e74 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_mini_328_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_atmega328_adafruit_adaf_c07e74`
<!-- block-examples:end -->
