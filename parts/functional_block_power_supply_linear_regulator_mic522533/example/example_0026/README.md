<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 26

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_c88f3e_b3

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit BMP180 · c88f3e](../../../oomp_project_github_adafruit_adafruit_bmp180_pcb_adafruit_bmp180_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c88f3e&block=B3) | [layout_001](layout_001/README.md) | U2, C1, C2 | proposed |
| [Adafruit BMP183 Breakout · d6cbe3](../../../oomp_project_github_adafruit_adafruit_bmp183_breakout_pcb_adafruit_bmp183_breakout_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6cbe3&block=B3) | [layout_002](layout_002/README.md) | U2, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c88f3e B3">](circuit.svg)

Diagram from c88f3e · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c88f3e | U2 · IN | Input bypass · C2 10uF · +5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c88f3e&block=B3) |
| c88f3e | U2 · OUT | Output bypass · C1 10uF · +3V3 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c88f3e&block=B3) |
| d6cbe3 | U2 · IN | Input bypass · C2 10uF · +5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6cbe3&block=B3) |
| d6cbe3 | U2 · OUT | Output bypass · C1 10uF · +3V3 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d6cbe3&block=B3) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [c88f3e analysis](../../../../parts/oomp_project_github_adafruit_adafruit_bmp180_pcb_adafruit_bmp180_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_c88f3e_b3`
<!-- block-examples:end -->
