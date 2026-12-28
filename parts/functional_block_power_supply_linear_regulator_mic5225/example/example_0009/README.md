<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 9

[functional_block_power_supply_linear_regulator_mic5225](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_32819d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit LPS35 HW · 32819d](../../../oomp_project_github_adafruit_adafruit_lps3_x_pcb_adafruit_lps35_hw_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32819d&block=B4) | layout_001 | U2, C1, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 32819d B4">](circuit.svg)

Diagram from 32819d · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 32819d | U2 · IN | Input bypass · C1 10uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32819d&block=B4) |
| 32819d | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32819d&block=B4) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [32819d analysis](../../../../parts/oomp_project_github_adafruit_adafruit_lps3_x_pcb_adafruit_lps35_hw_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5225_adafruit_adaf_32819d`
<!-- block-examples:end -->
