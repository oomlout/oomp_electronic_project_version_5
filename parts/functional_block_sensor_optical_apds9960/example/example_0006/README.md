<!-- block-examples:start -->
# Optical sensor · APDS-9960 · Example 6

[functional_block_sensor_optical_apds9960](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · soldered_electronics / sold_8babd4

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [APDS-9960 Breakout · 8babd4](../../../oomp_project_github_soldered_electronics_color_gesture_sensor_apds_9960_breakout_hardware_design_sensor_color_gesture_apds9960_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8babd4&block=B6) | layout_001 | U1, C1, C2 | proposed |
| [APDS-9960 Breakout · c5614e](../../../oomp_project_github_soldered_electronics_color_and_gesture_sensor_apds_9960_breakout_hardware_design_sensor_color_gesture_apds9960_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c5614e&block=B6) | layout_001 | U1, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 8babd4 B6">](circuit.svg)

Diagram from 8babd4 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 8babd4 | U1 · VDD | Local bypass · C1 1uF · 3V3 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8babd4&block=B6) |
| 8babd4 | U1 · VDD | Local bypass · C2 68uF · 3V3 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8babd4&block=B6) |
| c5614e | U1 · VDD | Local bypass · C1 1uF · 3V3 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c5614e&block=B6) |
| c5614e | U1 · VDD | Local bypass · C2 68uF · 3V3 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c5614e&block=B6) |

## Components

[electronic_sensor_apds_9960_broadcom_apds_9960](https://oom.lt/electronic_sensor_apds_9960_broadcom_apds_9960), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_1210_68_micro_farad](https://oom.lt/electronic_capacitor_1210_68_micro_farad)

First listed board · [8babd4 analysis](../../../../parts/oomp_project_github_soldered_electronics_color_gesture_sensor_apds_9960_breakout_hardware_design_sensor_color_gesture_apds9960_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_optical_apds9960_soldered_electronics_sold_8babd4`
<!-- block-examples:end -->
