<!-- block-examples:start -->
# Current sensor · INA219BIDCNT · Example 3

[functional_block_sensor_current_ina219](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_ad9943_b5

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit INA219 STEMMA QT · ad9943](../../../oomp_project_github_adafruit_adafruit_ina219_current_sensor_pcb_adafruit_ina219_stemma_qt_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad9943&block=B5) | layout_001 | U1, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on ad9943 B5">](circuit.svg)

Diagram from ad9943 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| ad9943 | U1 · VCC | Local bypass · C1 0.1µF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad9943&block=B5) |
| ad9943 | U1 · VCC | Local bypass · C2 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad9943&block=B5) |

## Components

INA219BIDCNT, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [ad9943 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_ina219_current_sensor_pcb_adafruit_ina219_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_current_ina219_adafruit_adaf_ad9943_b5`
<!-- block-examples:end -->
