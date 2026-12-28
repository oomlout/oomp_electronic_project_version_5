<!-- block-examples:start -->
# Optical sensor · APDS9999 · Example 1

[functional_block_sensor_optical_apds9999](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_3f3a63

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit APDS9999 Proximity Light Color Sensor · 3f3a63](../../../oomp_project_github_adafruit_adafruit_apds9999_proximity_light_and_color_sensor_pcb_adafruit_apds9999_proximity_light_color_sensor_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f3a63&block=B6) | layout_001 | U1, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 3f3a63 B6">](circuit.svg)

Diagram from 3f3a63 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 3f3a63 | U1 · VDD | Local bypass · C1 0.1uF · 3.3V to GND (inferred, 2.66 mm) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f3a63&block=B8) |
| 3f3a63 | U1 · VDD | Local bypass · C4 10uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f3a63&block=B6) |

## Components

APDS9999, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [3f3a63 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_apds9999_proximity_light_and_color_sensor_pcb_adafruit_apds9999_proximity_light_color_sensor_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_optical_apds9999_adafruit_adaf_3f3a63`
<!-- block-examples:end -->
