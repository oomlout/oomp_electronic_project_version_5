<!-- block-examples:start -->
# Linear regulator · LT1117(3V3) · Example 2

[functional_block_power_supply_linear_regulator_lt1117](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_84953d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit 5in HDMI Backpack · 84953d](../../../oomp_project_github_adafruit_adafruit_5_hdmi_backpack_pcb_adafruit_5in_hdmi_backpack_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=84953d&block=B10) | layout_001 | U3, C13, C14, C25 | proposed |
| [Adafruit 7in HDMI Backpack · fb127e](../../../oomp_project_github_adafruit_adafruit_7_hdmi_backpack_pcb_adafruit_7in_hdmi_backpack_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fb127e&block=B10) | layout_001 | U3, C13, C14, C25 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 84953d B10">](circuit.svg)

Diagram from 84953d · B10. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 84953d | U3 · IN | Input bypass · C13 10uF · VIN to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=84953d&block=B10) |
| 84953d | U3 · IN | Input bypass · C25 1uF · VIN to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=84953d&block=B10) |
| 84953d | U3 · OUT | Output bypass · C14 10uF · VDD to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=84953d&block=B10) |
| fb127e | U3 · IN | Input bypass · C13 10uF · VIN to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fb127e&block=B10) |
| fb127e | U3 · IN | Input bypass · C25 1uF · VIN to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fb127e&block=B10) |
| fb127e | U3 · OUT | Output bypass · C14 10uF · VDD to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fb127e&block=B10) |

## Components

LT1117(3V3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad)

First listed board · [84953d analysis](../../../../parts/oomp_project_github_adafruit_adafruit_5_hdmi_backpack_pcb_adafruit_5in_hdmi_backpack_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_lt1117_adafruit_adaf_84953d`
<!-- block-examples:end -->
