<!-- block-examples:start -->
# Haptic · DRV2605LDGS · Example 1

[functional_block_drive_haptic_drv2605l](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_136941

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit DRV2605 L STEMMA QT · 136941](../../../oomp_project_github_adafruit_adafruit_drv2605_pcb_adafruit_drv2605_l_stemma_qt_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=136941&block=B3) | layout_001 | U1, C1, C3, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 136941 B3">](circuit.svg)

Diagram from 136941 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 136941 | U1 · VDD | Local bypass · C1 0.1uF · VCC to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=136941&block=B3) |
| 136941 | U1 · VDD | Local bypass · C3 10uF · VCC to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=136941&block=B3) |
| 136941 | U1 · VDD | Local bypass · C5 1uF · VCC to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=136941&block=B3) |

## Components

DRV2605LDGS, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [136941 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_drv2605_pcb_adafruit_drv2605_l_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_drive_haptic_drv2605l_adafruit_adaf_136941`
<!-- block-examples:end -->
