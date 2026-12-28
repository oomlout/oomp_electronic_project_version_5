<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 12

[functional_block_power_supply_linear_regulator_mic5225](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_578811

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit tftcaptouchshield · 578811](../../../oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tftcaptouchshield_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B6) | layout_001 | IC4, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 578811 B6">](circuit.svg)

Diagram from 578811 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 578811 | IC4 · VIN | Input bypass · C5 10uF · +5V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B6) |
| 578811 | IC4 · VOUT | Output bypass · C1 10uF · 3.3V to GND (inferred, 2.26 mm) | [B26](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=578811&block=B26) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [578811 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tftcaptouchshield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5225_adafruit_adaf_578811`
<!-- block-examples:end -->
