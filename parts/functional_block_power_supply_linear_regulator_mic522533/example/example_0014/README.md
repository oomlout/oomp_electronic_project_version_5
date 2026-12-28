<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 14

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_89a165

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Ultimate GPS Shield · 89a165](../../../oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_shield_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=89a165&block=B4) | layout_001 | U2, C2, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 89a165 B4">](circuit.svg)

Diagram from 89a165 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 89a165 | U2 · IN | Input bypass · C3 10uF · +5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=89a165&block=B4) |
| 89a165 | U2 · OUT | Output bypass · C2 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=89a165&block=B4) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [89a165 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_ultimate_gps_adafruit_ultimate_gps_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_89a165`
<!-- block-examples:end -->
