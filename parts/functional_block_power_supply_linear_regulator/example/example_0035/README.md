<!-- block-examples:start -->
# Linear regulator · SE5218 · Example 35

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · soldered_electronics / sold_8babd4

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [APDS-9960 Breakout · 8babd4](../../../oomp_project_github_soldered_electronics_color_gesture_sensor_apds_9960_breakout_hardware_design_sensor_color_gesture_apds9960_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8babd4&block=B5) | [layout_001](layout_001/README.md) | U3, C5 | proposed |
| [APDS-9960 Breakout · c5614e](../../../oomp_project_github_soldered_electronics_color_and_gesture_sensor_apds_9960_breakout_hardware_design_sensor_color_gesture_apds9960_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c5614e&block=B5) | [layout_001](layout_001/README.md) | U3, C5 | proposed |
| [CCS811 Breakout · 27af3f](../../../oomp_project_github_soldered_electronics_air_quality_sensor_ccs811_breakout_hardware_design_sensor_air_quality_ccs811_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27af3f&block=B5) | [layout_002](layout_002/README.md) | U3, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 8babd4 B5">](circuit.svg)

Diagram from 8babd4 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 8babd4 | U3 · VOUT | Output bypass · C5 2.2uF · 3V3 to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8babd4&block=B5) |
| c5614e | U3 · VOUT | Output bypass · C5 2.2uF · 3V3 to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c5614e&block=B5) |
| 27af3f | U3 · VOUT | Output bypass · C3 2.2uF · 3V3 to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27af3f&block=B5) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_se5218](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_se5218), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad)

First listed board · [8babd4 analysis](../../../../parts/oomp_project_github_soldered_electronics_color_gesture_sensor_apds_9960_breakout_hardware_design_sensor_color_gesture_apds9960_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_soldered_electronics_sold_8babd4`
<!-- block-examples:end -->
