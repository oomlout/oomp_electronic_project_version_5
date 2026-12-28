<!-- block-examples:start -->
# Linear regulator · MIC5225-5.0 · Example 3

[functional_block_power_supply_linear_regulator_mic522550](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_ab207e

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Metro Mini · ab207e](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_mini_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B5) | [layout_001](layout_001/README.md) | U1, C12, C2 | proposed |
| [Metro Mini 328 STEMMA QT · c07e74](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_mini_328_stemma_qt_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c07e74&block=B8) | [layout_002](layout_002/README.md) | U1, C12, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on ab207e B5">](circuit.svg)

Diagram from ab207e · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| ab207e | U1 · IN | Input bypass · C12 10uF · VIN to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B5) |
| ab207e | U1 · OUT | Output bypass · C2 10uF · +5V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B5) |
| c07e74 | U1 · IN | Input bypass · C12 10uF · VIN to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c07e74&block=B8) |
| c07e74 | U1 · OUT | Output bypass · C2 10uF · +5V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c07e74&block=B8) |

## Components

MIC5225-5.0, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [ab207e analysis](../../../../parts/oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_mini_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522550_adafruit_adaf_ab207e`
<!-- block-examples:end -->
