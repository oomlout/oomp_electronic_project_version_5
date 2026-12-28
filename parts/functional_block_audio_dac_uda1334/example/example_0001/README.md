<!-- block-examples:start -->
# DAC · UDA1334ATS · Example 1

[functional_block_audio_dac_uda1334](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_3ac638

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit I2 S Audio UDA1334 Bonnet · 3ac638](../../../oomp_project_github_adafruit_adafruit_i2_s_audio_bonnet_for_raspberry_pi_pcb_adafruit_i2_s_audio_uda1334_bonnet_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ac638&block=B1) | layout_001 | U1, C1, C2, C3, C5, C14, FB1, FB2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 3ac638 B1">](circuit.svg)

Diagram from 3ac638 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 3ac638 | U1 · VDDA | Local bypass · C1 0.1uF · Net-(FB1-P$1) to AGND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ac638&block=B1) |
| 3ac638 | U1 · VDDD | Local bypass · C3 0.1uF · 3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ac638&block=B1) |
| 3ac638 | U1 · VDDA | Local bypass · C5 10uF · Net-(FB1-P$1) to AGND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ac638&block=B1) |

## Components

UDA1334ATS, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), Ferrite, Ferrite

First listed board · [3ac638 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_i2_s_audio_bonnet_for_raspberry_pi_pcb_adafruit_i2_s_audio_uda1334_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_audio_dac_uda1334_adafruit_adaf_3ac638`
<!-- block-examples:end -->
