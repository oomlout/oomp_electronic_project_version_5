<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 3

[functional_block_power_supply_linear_regulator_mic5225](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_0ab7f0

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit 1.54in e Ink Breakout · 0ab7f0](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_1_54in_e_ink_breakout_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ab7f0&block=B3) | [layout_001](layout_001/README.md) | U2, C20, C21 | proposed |
| [Adafruit 2.13in Tri Color e Ink Display · 184dd4](../../../oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_2_13in_tri_color_e_ink_display_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=184dd4&block=B3) | [layout_002](layout_002/README.md) | U2, C20, C21 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 0ab7f0 B3">](circuit.svg)

Diagram from 0ab7f0 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 0ab7f0 | U2 · IN | Input bypass · C20 10µF · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ab7f0&block=B3) |
| 0ab7f0 | U2 · OUT | Output bypass · C21 10µF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ab7f0&block=B3) |
| 184dd4 | U2 · IN | Input bypass · C20 10µF · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=184dd4&block=B3) |
| 184dd4 | U2 · OUT | Output bypass · C21 10µF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=184dd4&block=B3) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [0ab7f0 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_e_paper_display_breakout_pcbs_adafruit_1_54in_e_ink_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5225_adafruit_adaf_0ab7f0`
<!-- block-examples:end -->
