<!-- block-examples:start -->
# DAC · UDA1334ATS · Example 4

[functional_block_audio_dac](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_702cc9

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit UDA1334 I2 S DAC · 702cc9](../../../oomp_project_github_adafruit_adafruit_uda1334_a_i2_s_stereo_dac_pcb_adafruit_uda1334_i2_s_dac_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=702cc9&block=B1) | layout_001 | U1, C1, C2, C3, C4, C5, C9 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 702cc9 B1">](circuit.svg)

Diagram from 702cc9 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 702cc9 | U1 · VDDA | Local bypass · C1 0.1uF · Net-(FB1-P$1) to AGND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=702cc9&block=B1) |
| 702cc9 | U1 · VDDA | Local bypass · C2 10uF · Net-(FB1-P$1) to AGND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=702cc9&block=B1) |
| 702cc9 | U1 · VDDD | Local bypass · C3 0.1uF · 3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=702cc9&block=B1) |
| 702cc9 | U1 · VDDD | Local bypass · C4 10uF · 3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=702cc9&block=B1) |

## Components

UDA1334ATS, [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad)

First listed board · [702cc9 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_uda1334_a_i2_s_stereo_dac_pcb_adafruit_uda1334_i2_s_dac_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_audio_dac_adafruit_adaf_702cc9`
<!-- block-examples:end -->
