<!-- block-examples:start -->
# Microcontroller · ATMEGA328P · Example 3

[functional_block_controller_microcontroller_atmega328](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_44504f

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Feather 328 P · 44504f](../../../oomp_project_github_adafruit_adafruit_feather_328_p_pcb_adafruit_feather_328_p_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44504f&block=B10) | layout_001 | IC2, C9 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 44504f B10">](circuit.svg)

Diagram from 44504f · B10. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 44504f | IC2 · AVCC | Local bypass · C10 0.1uF · 3.3V to GND (inferred, 2.23 mm) | [B18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44504f&block=B18) |
| 44504f | IC2 · VCC | Local bypass · C9 0.1uF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44504f&block=B10) |

## Components

ATMEGA328P, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [44504f analysis](../../../../parts/oomp_project_github_adafruit_adafruit_feather_328_p_pcb_adafruit_feather_328_p_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_atmega328_adafruit_adaf_44504f`
<!-- block-examples:end -->
