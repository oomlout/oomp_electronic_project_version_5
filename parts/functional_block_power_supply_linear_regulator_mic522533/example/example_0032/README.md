<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3V · Example 32

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_f05299

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [adafruit flora mainboard 2 · f05299](../../../oomp_project_github_adafruit_adafruit_flora_mainboard_adafruit_flora_mainboard_2_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f05299&block=B10) | layout_001 | IC2, C4, C5, C7 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on f05299 B10">](circuit.svg)

Diagram from f05299 · B10. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| f05299 | IC2 · VIN | Input bypass · C4 10uF · VCC to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f05299&block=B10) |
| f05299 | IC2 · VIN | Input bypass · C5 10uF · VCC to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f05299&block=B10) |
| f05299 | IC2 · VOUT | Output bypass · C7 10uF · +3V3 to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f05299&block=B10) |

## Components

MIC5225-3.3V, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [f05299 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_flora_mainboard_adafruit_flora_mainboard_2_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_f05299`
<!-- block-examples:end -->
