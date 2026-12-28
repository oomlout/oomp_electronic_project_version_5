<!-- block-examples:start -->
# Linear regulator · MIC5225-5v · Example 1

[functional_block_power_supply_linear_regulator_mic52255](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_31f146

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Pro Trinket 5v0 · 31f146](../../../oomp_project_github_adafruit_adafruit_pro_trinket_pcbs_adafruit_pro_trinket_5v0_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31f146&block=B6) | layout_001 | IC2, C1, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 31f146 B6">](circuit.svg)

Diagram from 31f146 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 31f146 | IC2 · VIN | Input bypass · C1 10uF · VBAT to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31f146&block=B6) |
| 31f146 | IC2 · VOUT | Output bypass · C8 10uF · +5V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31f146&block=B6) |

## Components

MIC5225-5v, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [31f146 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_pro_trinket_pcbs_adafruit_pro_trinket_5v0_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic52255_adafruit_adaf_31f146`
<!-- block-examples:end -->
