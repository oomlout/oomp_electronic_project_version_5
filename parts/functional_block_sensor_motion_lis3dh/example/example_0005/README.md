<!-- block-examples:start -->
# Motion sensor · LIS3DH · Example 5

[functional_block_sensor_motion_lis3dh](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_848244

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Eye Lights LED Glasses Driver · 848244](../../../oomp_project_github_adafruit_adafruit_eye_lights_led_glasses_and_driver_pcb_adafruit_eye_lights_led_glasses_driver_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=848244&block=B10) | layout_001 | IC4, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 848244 B10">](circuit.svg)

Diagram from 848244 · B10. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 848244 | IC4 · VDD | Local bypass · C3 0.1uF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=848244&block=B10) |
| 848244 | IC4 · VDDIO | Local bypass · C4 0.1uF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=848244&block=B10) |

## Components

[electronic_sensor_accelerometer_lga_16_st_lis3dhtr](https://oom.lt/electronic_sensor_accelerometer_lga_16_st_lis3dhtr), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [848244 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_eye_lights_led_glasses_and_driver_pcb_adafruit_eye_lights_led_glasses_driver_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_lis3dh_adafruit_adaf_848244`
<!-- block-examples:end -->
