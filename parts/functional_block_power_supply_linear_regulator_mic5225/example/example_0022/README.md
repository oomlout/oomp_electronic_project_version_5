<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3v · Example 22

[functional_block_power_supply_linear_regulator_mic5225](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_aea37d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit 1.5 128x128 RGB OLED · aea37d](../../../oomp_project_github_adafruit_adafruit_1_5inch_color_oled_pcb_adafruit_1_5_128x128_rgb_oled_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aea37d&block=B4) | layout_001 | U2, C6, C9 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on aea37d B4">](circuit.svg)

Diagram from aea37d · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| aea37d | U2 · IN | Input bypass · C6 10uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aea37d&block=B4) |
| aea37d | U2 · OUT | Output bypass · C9 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aea37d&block=B4) |

## Components

MIC5225-3.3v, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [aea37d analysis](../../../../parts/oomp_project_github_adafruit_adafruit_1_5inch_color_oled_pcb_adafruit_1_5_128x128_rgb_oled_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5225_adafruit_adaf_aea37d`
<!-- block-examples:end -->
