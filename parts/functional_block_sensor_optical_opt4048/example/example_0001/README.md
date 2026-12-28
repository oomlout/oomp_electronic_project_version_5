<!-- block-examples:start -->
# Optical sensor · OPT4048 · Example 1

[functional_block_sensor_optical_opt4048](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_acd6e5_b4

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit OPT4048 XYZ Color Sensor · acd6e5](../../../oomp_project_github_adafruit_adafruit_opt4048_xyz_color_sensor_pcb_adafruit_opt4048_xyz_color_sensor_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acd6e5&block=B4) | layout_001 | U1, C1, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on acd6e5 B4">](circuit.svg)

Diagram from acd6e5 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| acd6e5 | U1 · VDD | Local bypass · C1 0.1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acd6e5&block=B4) |
| acd6e5 | U1 · VDD | Local bypass · C3 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acd6e5&block=B4) |

## Components

OPT4048, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [acd6e5 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_opt4048_xyz_color_sensor_pcb_adafruit_opt4048_xyz_color_sensor_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_optical_opt4048_adafruit_adaf_acd6e5_b4`
<!-- block-examples:end -->
