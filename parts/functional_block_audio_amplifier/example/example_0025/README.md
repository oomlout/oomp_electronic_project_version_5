<!-- block-examples:start -->
# Amplifier · MAX98357A · Example 25

[functional_block_audio_amplifier](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_96af0a

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Audio BFF PCB · 96af0a](../../../oomp_project_github_adafruit_adafruit_audio_bff_pcb_adafruit_audio_bff_pcb_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=96af0a&block=B2) | layout_001 | U1, C1, C2, R2, SJ1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 96af0a B2">](circuit.svg)

Diagram from 96af0a · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 96af0a | U1 · VDD | Local bypass · C1 0.1uF · +5V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=96af0a&block=B2) |
| 96af0a | U1 · VDD | Local bypass · C2 10uF · +5V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=96af0a&block=B2) |

## Components

MAX98357A, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_resistor_0402_1000000_ohm](https://oom.lt/electronic_resistor_0402_1000000_ohm), SOLDERJUMPER_2WAY

First listed board · [96af0a analysis](../../../../parts/oomp_project_github_adafruit_adafruit_audio_bff_pcb_adafruit_audio_bff_pcb_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_audio_amplifier_adafruit_adaf_96af0a`
<!-- block-examples:end -->
