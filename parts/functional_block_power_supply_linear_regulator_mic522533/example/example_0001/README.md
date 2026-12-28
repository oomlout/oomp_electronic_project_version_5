<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 1

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_11c933

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit BME680 Original · 11c933](../../../oomp_project_github_adafruit_adafruit_bme680_pcb_adafruit_bme680_original_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=11c933&block=B3) | layout_001 | U2, C1, C3 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 11c933 B3">](circuit.svg)

Diagram from 11c933 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 11c933 | U2 · IN | Input bypass · C1 10uF · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=11c933&block=B3) |
| 11c933 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=11c933&block=B3) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [11c933 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_bme680_pcb_adafruit_bme680_original_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_11c933`
<!-- block-examples:end -->
