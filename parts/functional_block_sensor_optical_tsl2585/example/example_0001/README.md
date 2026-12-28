<!-- block-examples:start -->
# Optical sensor · TSL2585 · Example 1

[functional_block_sensor_optical_tsl2585](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_b5e3d2

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit TSL2585 Digital UVA and Ambient Light Sensor - STEMMA QT · b5e3d2](../../../oomp_project_github_adafruit_adafruit_tsl2585_digital_uva_and_ambient_light_sensor_pcb_adafruit_tsl2585_digital_uva_and_ambient_light_sensor_stemma_qt_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5e3d2&block=B5) | layout_001 | U2, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b5e3d2 B5">](circuit.svg)

Diagram from b5e3d2 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b5e3d2 | U2 · VDD | Local bypass · C1 0.1uF · 1.8V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5e3d2&block=B5) |
| b5e3d2 | U2 · VDD | Local bypass · C3 10uF · 1.8V to GND (inferred, 3.34 mm) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b5e3d2&block=B12) |

## Components

TSL2585, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [b5e3d2 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_tsl2585_digital_uva_and_ambient_light_sensor_pcb_adafruit_tsl2585_digital_uva_and_ambient_light_sensor_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_optical_tsl2585_adafruit_adaf_b5e3d2`
<!-- block-examples:end -->
