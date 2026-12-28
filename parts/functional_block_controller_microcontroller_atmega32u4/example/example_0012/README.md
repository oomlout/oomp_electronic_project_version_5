<!-- block-examples:start -->
# Microcontroller · 32U4 · Example 12

[functional_block_controller_microcontroller_atmega32u4](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_a8c1f3

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Lily Pad USB Plus Standalone · a8c1f3](../../../oomp_project_github_sparkfun_lily_pad_usb_plus_standalone_lily_pad_usb_plus_standalone_current/README.md#inside-the-board) | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B11) | layout_001 | U5, C2, C3, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on a8c1f3 B11">](circuit.svg)

Diagram from a8c1f3 · B11. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| a8c1f3 | U5 · VCC | Local bypass · C2 0.1uF · 3.3V to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B11) |
| a8c1f3 | U5 · VCC | Local bypass · C3 0.1uF · 3.3V to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B11) |
| a8c1f3 | U5 · AVCC | Local bypass · C4 0.1uF · 3.3V to GND (inferred, 2.07 mm) | [B25](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B25) |
| a8c1f3 | U5 · AVCC | Local bypass · C5 1.0uF · 3.3V to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8c1f3&block=B11) |

## Components

32U4, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [a8c1f3 analysis](../../../../parts/oomp_project_github_sparkfun_lily_pad_usb_plus_standalone_lily_pad_usb_plus_standalone_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_atmega32u4_sparkfun_spar_a8c1f3`
<!-- block-examples:end -->
