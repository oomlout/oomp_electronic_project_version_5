<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3v · Example 13

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_80430a

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Pro Trinket 3v3 · 80430a](../../../oomp_project_github_adafruit_adafruit_pro_trinket_pcbs_adafruit_pro_trinket_3v3_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80430a&block=B7) | layout_001 | IC2, C1, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 80430a B7">](circuit.svg)

Diagram from 80430a · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 80430a | IC2 · VIN | Input bypass · C1 10uF · Net-(IC2-EN) to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80430a&block=B7) |
| 80430a | IC2 · VOUT | Output bypass · C8 10uF · +3V3 to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80430a&block=B7) |

## Components

MIC5225-3.3v, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [80430a analysis](../../../../parts/oomp_project_github_adafruit_adafruit_pro_trinket_pcbs_adafruit_pro_trinket_3v3_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_80430a`
<!-- block-examples:end -->
