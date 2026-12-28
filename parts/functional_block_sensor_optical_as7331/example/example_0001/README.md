<!-- block-examples:start -->
# Optical sensor · AS7331-AQFT · Example 1

[functional_block_sensor_optical_as7331](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_0d1b47

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit AS7331 UV UVA UVB UVC Sensor · 0d1b47](../../../oomp_project_github_adafruit_adafruit_as7331_uv_uva_uvb_uvc_sensor_pcb_adafruit_as7331_uv_uva_uvb_uvc_sensor_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d1b47&block=B6) | layout_001 | U2, C1, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 0d1b47 B6">](circuit.svg)

Diagram from 0d1b47 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 0d1b47 | U2 · VDDA | Local bypass · C1 0.1uF · AVDD to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d1b47&block=B6) |
| 0d1b47 | U2 · VDDD | Local bypass · C3 0.1uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d1b47&block=B6) |
| 0d1b47 | U2 · VDDD | Local bypass · C4 10uF · 3.3V to GND (inferred, 1.82 mm) | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d1b47&block=B13) |

## Components

AS7331-AQFT, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [0d1b47 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_as7331_uv_uva_uvb_uvc_sensor_pcb_adafruit_as7331_uv_uva_uvb_uvc_sensor_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_optical_as7331_adafruit_adaf_0d1b47`
<!-- block-examples:end -->
