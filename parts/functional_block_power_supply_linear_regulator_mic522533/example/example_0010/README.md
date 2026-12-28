<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 10

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_47254b

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Bluefruit LE Micro · 47254b](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_micro_pcb_adafruit_bluefruit_le_micro_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B8) | layout_001 | U2, C6, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 47254b B8">](circuit.svg)

Diagram from 47254b · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 47254b | U2 · IN | Input bypass · C6 10µF · Net-(U2-EN) to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B8) |
| 47254b | U2 · OUT | Output bypass · C8 10µF · +3V3 to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B8) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [47254b analysis](../../../../parts/oomp_project_github_adafruit_adafruit_bluefruit_le_micro_pcb_adafruit_bluefruit_le_micro_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_47254b`
<!-- block-examples:end -->
