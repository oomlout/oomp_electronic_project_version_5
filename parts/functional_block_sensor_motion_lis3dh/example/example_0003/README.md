<!-- block-examples:start -->
# Motion sensor · LIS3DH · Example 3

[functional_block_sensor_motion_lis3dh](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_6d7cd2

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Py Gamer · 6d7cd2](../../../oomp_project_github_adafruit_adafruit_py_gamer_pcb_adafruit_py_gamer_current/README.md#inside-the-board) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d7cd2&block=B12) | layout_001 | IC4, C14, C2 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 6d7cd2 B12">](circuit.svg)

Diagram from 6d7cd2 · B12. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 6d7cd2 | IC4 · VDDIO | Local bypass · C14 10uF · +3V3 to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d7cd2&block=B12) |
| 6d7cd2 | IC4 · VDD | Local bypass · C2 1uF · +3V3 to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d7cd2&block=B12) |

## Components

[electronic_sensor_accelerometer_lga_16_st_lis3dhtr](https://oom.lt/electronic_sensor_accelerometer_lga_16_st_lis3dhtr), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [6d7cd2 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_py_gamer_pcb_adafruit_py_gamer_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_lis3dh_adafruit_adaf_6d7cd2`
<!-- block-examples:end -->
