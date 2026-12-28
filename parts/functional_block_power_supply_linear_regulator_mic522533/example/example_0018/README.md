<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 18

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_a02a5f

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [TSL2561 STEMMA · a02a5f](../../../oomp_project_github_adafruit_tsl2561_breakout_board_pcb_tsl2561_stemma_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a02a5f&block=B4) | [layout_001](layout_001/README.md) | U2, C1, C2 | proposed |
| [Adafruit STEMMA Soil Sensor · e56f1b](../../../oomp_project_github_adafruit_adafruit_stemma_soil_sensor_pcb_adafruit_stemma_soil_sensor_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e56f1b&block=B5) | [layout_002](layout_002/README.md) | U2, C3, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on a02a5f B4">](circuit.svg)

Diagram from a02a5f · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| a02a5f | U2 · IN | Input bypass · C2 10uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a02a5f&block=B4) |
| a02a5f | U2 · OUT | Output bypass · C1 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a02a5f&block=B4) |
| e56f1b | U2 · IN | Input bypass · C5 10uF · VIN to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e56f1b&block=B5) |
| e56f1b | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e56f1b&block=B5) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [a02a5f analysis](../../../../parts/oomp_project_github_adafruit_tsl2561_breakout_board_pcb_tsl2561_stemma_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_a02a5f`
<!-- block-examples:end -->
