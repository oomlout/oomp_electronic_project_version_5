<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 3

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_267362

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit MPR pressure sensor · 267362](../../../oomp_project_github_adafruit_adafruit_mprls_pressure_sensor_breakout_pcb_adafruit_mpr_pressure_sensor_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=267362&block=B3) | [layout_001](layout_001/README.md) | U2, C2, C3 | proposed |
| [Adafruit TSL2591 Original · 9edf97](../../../oomp_project_github_adafruit_adafruit_tsl2591_breakout_pcb_adafruit_tsl2591_original_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9edf97&block=B3) | [layout_002](layout_002/README.md) | U2, C2, C3 | proposed |
| [Adafruit VEML6075 · e8b92a](../../../oomp_project_github_adafruit_adafruit_veml6075_uv_sensor_pcb_adafruit_veml6075_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8b92a&block=B3) | [layout_003](layout_003/README.md) | U2, C2, C3 | proposed |
| [TSL2561 5V Rev A · 581591](../../../oomp_project_github_adafruit_tsl2561_breakout_board_pcb_tsl2561_5v_rev_a_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=581591&block=B3) | [layout_004](layout_004/README.md) | U2, C2, C3 | proposed |
| [Adafruit MAX31850 · b77209](../../../oomp_project_github_adafruit_adafruit_max31850_thermocouple_breakout_board_adafruit_max31850_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b77209&block=B3) | [layout_005](layout_005/README.md) | U2, C1, C2 | proposed |
| [Adafruit BMP388 · 382387](../../../oomp_project_github_adafruit_adafruit_bmp3xx_pcb_adafruit_bmp388_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382387&block=B5) | [layout_006](layout_006/README.md) | U2, C1, C3 | proposed |
| [Adafruit UDA1334 I2 S DAC · 702cc9](../../../oomp_project_github_adafruit_adafruit_uda1334_a_i2_s_stereo_dac_pcb_adafruit_uda1334_i2_s_dac_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=702cc9&block=B5) | [layout_007](layout_007/README.md) | U2, C11, C12 | proposed |
| [Adafruit MPR121 Breakout · d87c7e](../../../oomp_project_github_adafruit_adafruit_mpr121_pcb_adafruit_mpr121_breakout_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d87c7e&block=B5) | [layout_008](layout_008/README.md) | U4, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 267362 B3">](circuit.svg)

Diagram from 267362 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 267362 | U2 · IN | Input bypass · C2 10uF · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=267362&block=B3) |
| 267362 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=267362&block=B3) |
| 9edf97 | U2 · IN | Input bypass · C2 10uF · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9edf97&block=B3) |
| 9edf97 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9edf97&block=B3) |
| e8b92a | U2 · IN | Input bypass · C2 10uF · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8b92a&block=B3) |
| e8b92a | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8b92a&block=B3) |
| 581591 | U2 · IN | Input bypass · C2 10uF · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=581591&block=B3) |
| 581591 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=581591&block=B3) |
| b77209 | U2 · IN | Input bypass · C1 10uF · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b77209&block=B3) |
| b77209 | U2 · OUT | Output bypass · C2 10uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b77209&block=B3) |
| 382387 | U2 · IN | Input bypass · C1 10uF · VIN to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382387&block=B5) |
| 382387 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=382387&block=B5) |
| 702cc9 | U2 · IN | Input bypass · C11 10uF · VIN to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=702cc9&block=B5) |
| 702cc9 | U2 · OUT | Output bypass · C12 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=702cc9&block=B5) |
| d87c7e | U4 · IN | Input bypass · C1 10uF · VIN to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d87c7e&block=B5) |
| d87c7e | U4 · OUT | Output bypass · C2 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d87c7e&block=B5) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [267362 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_mprls_pressure_sensor_breakout_pcb_adafruit_mpr_pressure_sensor_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_267362`
<!-- block-examples:end -->
