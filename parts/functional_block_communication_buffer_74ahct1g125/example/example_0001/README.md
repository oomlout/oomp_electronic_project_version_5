<!-- block-examples:start -->
# Buffer · 74AHCT1G125DBV · Example 1

[functional_block_communication_buffer_74ahct1g125](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_cc30f0

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Neo Pixel Driver BFF · cc30f0](../../../oomp_project_github_adafruit_adafruit_neo_pixel_driver_bff_pcb_adafruit_neo_pixel_driver_bff_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc30f0&block=B1) | layout_001 | IC2, R1, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on cc30f0 B1">](circuit.svg)

Diagram from cc30f0 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| cc30f0 | IC2 · VCC | Local bypass · C3 10uF · +5V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc30f0&block=B1) |
| cc30f0 | IC2 · VCC | Local bypass · C4 1uF · +5V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cc30f0&block=B1) |

## Components

74AHCT1G125DBV, [electronic_resistor_0603_100_ohm](https://oom.lt/electronic_resistor_0603_100_ohm), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [cc30f0 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_neo_pixel_driver_bff_pcb_adafruit_neo_pixel_driver_bff_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_buffer_74ahct1g125_adafruit_adaf_cc30f0`
<!-- block-examples:end -->
