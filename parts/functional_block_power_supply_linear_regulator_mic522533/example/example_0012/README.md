<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 12

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_6dc38a

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit BNO055 · 6dc38a](../../../oomp_project_github_adafruit_adafruit_bno055_breakout_pcb_adafruit_bno055_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6dc38a&block=B3) | layout_001 | U1, C5, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 6dc38a B3">](circuit.svg)

Diagram from 6dc38a · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 6dc38a | U1 · IN | Input bypass · C5 10uF · 5.0V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6dc38a&block=B3) |
| 6dc38a | U1 · OUT | Output bypass · C6 10uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6dc38a&block=B3) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [6dc38a analysis](../../../../parts/oomp_project_github_adafruit_adafruit_bno055_breakout_pcb_adafruit_bno055_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_6dc38a`
<!-- block-examples:end -->
