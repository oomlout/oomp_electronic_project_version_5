<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3v · Example 4

[functional_block_power_supply_linear_regulator_mic5225](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_11b53a

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit 1.27 128x96 RGB OLED · 11b53a](../../../oomp_project_github_adafruit_adafruit_1_27inch_color_oled_breakout_pcb_adafruit_1_27_128x96_rgb_oled_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=11b53a&block=B4) | layout_001 | U2, C3, C6, C9 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 11b53a B4">](circuit.svg)

Diagram from 11b53a · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 11b53a | U2 · IN | Input bypass · C6 10uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=11b53a&block=B4) |
| 11b53a | U2 · OUT | Output bypass · C3 1.0uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=11b53a&block=B4) |
| 11b53a | U2 · OUT | Output bypass · C9 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=11b53a&block=B4) |

## Components

MIC5225-3.3v, [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [11b53a analysis](../../../../parts/oomp_project_github_adafruit_adafruit_1_27inch_color_oled_breakout_pcb_adafruit_1_27_128x96_rgb_oled_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5225_adafruit_adaf_11b53a`
<!-- block-examples:end -->
