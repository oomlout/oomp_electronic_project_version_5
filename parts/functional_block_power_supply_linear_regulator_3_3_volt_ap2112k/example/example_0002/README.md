<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 2

[functional_block_power_supply_linear_regulator_3_3_volt_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / stemma_qt / adaf_1231

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [ADXL345 STEMMA QT · 6afc22](../../../oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6afc22&block=B4) | [layout_001](layout_001/README.md) | U2, C2, C3 | pilot |
| [Adafruit BME680 · d42e21](../../../oomp_project_github_adafruit_adafruit_bme680_pcb_adafruit_bme680_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d42e21&block=B4) | [layout_002](layout_002/README.md) | U2, C2, C3 | pilot |
| [Adafruit BMP280 STEMMA QT · 18cbbd](../../../oomp_project_github_adafruit_adafruit_bmp280_breakout_pcb_adafruit_bmp280_stemma_qt_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=18cbbd&block=B4) | [layout_003](layout_003/README.md) | U2, C2, C3 | proposed |
| [Adafruit MLX90640 · 1c73f5](../../../oomp_project_github_adafruit_adafruit_mlx90640_pcb_adafruit_mlx90640_ir_thermal_camera_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c73f5&block=B4) | [layout_004](layout_004/README.md) | U2, C2, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 6afc22 B4">](circuit.svg)

Diagram from 6afc22 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 6afc22 | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6afc22&block=B4) |
| 6afc22 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6afc22&block=B4) |
| d42e21 | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d42e21&block=B4) |
| d42e21 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d42e21&block=B4) |
| 18cbbd | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=18cbbd&block=B4) |
| 18cbbd | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=18cbbd&block=B4) |
| 1c73f5 | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c73f5&block=B4) |
| 1c73f5 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c73f5&block=B4) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [6afc22 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_3_3_volt_ap2112k_adafruit_stemma_qt_adaf_1231`
<!-- block-examples:end -->
