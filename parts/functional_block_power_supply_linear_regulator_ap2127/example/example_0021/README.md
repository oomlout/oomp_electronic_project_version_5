<!-- block-examples:start -->
# Linear regulator · AP2127K-3.3 · Example 21

[functional_block_power_supply_linear_regulator_ap2127](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_acd6e5

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit OPT4048 XYZ Color Sensor · acd6e5](../../../oomp_project_github_adafruit_adafruit_opt4048_xyz_color_sensor_pcb_adafruit_opt4048_xyz_color_sensor_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acd6e5&block=B3) | [layout_001](layout_001/README.md) | U2, C2 | proposed |
| [Adafruit STHS34 PF80 IR Presence Sensor · b7ddcd](../../../oomp_project_github_adafruit_adafruit_sths34_pf80_ir_presence_sensor_pcb_adafruit_sths34_pf80_ir_presence_sensor_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7ddcd&block=B5) | [layout_002](layout_002/README.md) | U2, C2 | proposed |
| [Adafruit STCC4 and SHT41 CO2 Temperature and Humidity Sensor · 758303](../../../oomp_project_github_adafruit_adafruit_stcc4_and_sht41_co2_temperature_and_humidity_sensor_pcb_adafruit_stcc4_and_sht41_co2_temperature_and_humidity_sensor_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=758303&block=B5) | [layout_002](layout_002/README.md) | U2, C2 | proposed |
| [Adafruit AS7331 UV UVA UVB UVC Sensor · 0d1b47](../../../oomp_project_github_adafruit_adafruit_as7331_uv_uva_uvb_uvc_sensor_pcb_adafruit_as7331_uv_uva_uvb_uvc_sensor_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d1b47&block=B5) | [layout_003](layout_003/README.md) | U1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on acd6e5 B3">](circuit.svg)

Diagram from acd6e5 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| acd6e5 | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=acd6e5&block=B3) |
| b7ddcd | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7ddcd&block=B5) |
| b7ddcd | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND (inferred, 2.19 mm) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7ddcd&block=B7) |
| 758303 | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=758303&block=B5) |
| 758303 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND (inferred, 2.13 mm) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=758303&block=B10) |
| 0d1b47 | U1 · IN | Input bypass · C2 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d1b47&block=B5) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [acd6e5 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_opt4048_xyz_color_sensor_pcb_adafruit_opt4048_xyz_color_sensor_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2127_adafruit_adaf_acd6e5`
<!-- block-examples:end -->
