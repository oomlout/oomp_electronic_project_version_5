<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 18

[functional_block_power_supply_linear_regulator_mic5225](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_7705ad

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Bluefruit LE Shield · 7705ad](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_shield_pcb_adafruit_bluefruit_le_shield_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7705ad&block=B4) | layout_001 | IC4, C1, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 7705ad B4">](circuit.svg)

Diagram from 7705ad · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 7705ad | IC4 · VIN | Input bypass · C3 10uF · +5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7705ad&block=B4) |
| 7705ad | IC4 · VOUT | Output bypass · C1 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7705ad&block=B4) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [7705ad analysis](../../../../parts/oomp_project_github_adafruit_adafruit_bluefruit_le_shield_pcb_adafruit_bluefruit_le_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5225_adafruit_adaf_7705ad`
<!-- block-examples:end -->
