<!-- block-examples:start -->
# DAC · PCM5122 · Example 3

[functional_block_audio_dac](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_416d50

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit PCM5122 I2 S DAC · 416d50](../../../oomp_project_github_adafruit_adafruit_pcm5122_i2_s_dac_pcb_adafruit_pcm5122_i2_s_dac_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=416d50&block=B1) | layout_001 | U1, C2, C1, C13, C14, C3, R8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 416d50 B1">](circuit.svg)

Diagram from 416d50 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 416d50 | U1 · AVDD | Local bypass · C19 10uF · AVDD to AGND (inferred, 3.17 mm) | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=416d50&block=B13) |
| 416d50 | U1 · AVDD | Local bypass · C21 0.1uF · AVDD to AGND (inferred, 3.10 mm) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=416d50&block=B12) |

## Components

PCM5122, [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_resistor_0603_100000_ohm](https://oom.lt/electronic_resistor_0603_100000_ohm)

First listed board · [416d50 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_pcm5122_i2_s_dac_pcb_adafruit_pcm5122_i2_s_dac_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_audio_dac_adafruit_adaf_416d50`
<!-- block-examples:end -->
