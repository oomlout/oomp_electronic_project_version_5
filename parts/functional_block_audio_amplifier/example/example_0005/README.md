<!-- block-examples:start -->
# Amplifier · PAM8302 · Example 5

[functional_block_audio_amplifier](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_2e5374

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit STEMMA Audio Amp · 2e5374](../../../oomp_project_github_adafruit_adafruit_stemma_audio_amp_pcb_adafruit_stemma_audio_amp_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e5374&block=B1) | layout_001 | U2, R4, C2, C3, R1, R2, C1, C4, C7 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 2e5374 B1">](circuit.svg)

Diagram from 2e5374 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 2e5374 | U2 · VDD | Local bypass · C1 0.1uF · VIN to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e5374&block=B1) |
| 2e5374 | U2 · VDD | Local bypass · C4 10uF · VIN to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e5374&block=B1) |
| 2e5374 | U2 · VDD | Local bypass · C7 10uF · VIN to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e5374&block=B1) |

## Components

PAM8302, 10K Trim, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_resistor_0603_30000_ohm](https://oom.lt/electronic_resistor_0603_30000_ohm), [electronic_resistor_0603_30000_ohm](https://oom.lt/electronic_resistor_0603_30000_ohm), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [2e5374 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_stemma_audio_amp_pcb_adafruit_stemma_audio_amp_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_audio_amplifier_adafruit_adaf_2e5374`
<!-- block-examples:end -->
