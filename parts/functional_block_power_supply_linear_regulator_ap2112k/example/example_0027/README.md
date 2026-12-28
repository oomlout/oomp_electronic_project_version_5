<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 27

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_6609c1

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit SCD 41 · b9d961](../../../oomp_project_github_adafruit_adafruit_scd_4x_pcb_adafruit_scd_41_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b9d961&block=B4) | [layout_002](layout_002/README.md) | U2, C1, C2, C3 | proposed |
| [Adafruit SCD43 · 30c6a1](../../../oomp_project_github_adafruit_adafruit_scd_4x_pcb_adafruit_scd43_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=30c6a1&block=B4) | [layout_002](layout_002/README.md) | U2, C1, C2, C3 | proposed |
| [0.96in 128x64 OLED STEMMA QT · 83989f](../../../oomp_project_github_adafruit_adafruit_128x64_monochrome_oled_pcb_0_96in_128x64_oled_stemma_qt_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=83989f&block=B8) | [layout_003](layout_003/README.md) | U2, C1, C2, C3 | proposed |
| [Adafruit 1.3in 128x64 OLED STEMMA QT · f2a7ab](../../../oomp_project_github_adafruit_adafruit_1_3inch_128x64_mono_oled_pcb_adafruit_1_3in_128x64_oled_stemma_qt_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f2a7ab&block=B7) | [layout_004](layout_004/README.md) | U2, C1, C2, C3 | proposed |
| [Adafruit Grayscale 1.5 inch 128x128 OLED · 480c7c](../../../oomp_project_github_adafruit_adafruit_grayscale_1_5_inch_128x128_oled_pcb_adafruit_grayscale_1_5_inch_128x128_oled_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480c7c&block=B8) | [layout_004](layout_004/README.md) | U2, C1, C2, C3 | proposed |
| [Adafruit Monochrome 1.12in 128x128 OLED · ee9b72](../../../oomp_project_github_adafruit_adafruit_1_12in_128x128_oled_pcb_adafruit_monochrome_1_12in_128x128_oled_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee9b72&block=B8) | [layout_004](layout_004/README.md) | U2, C1, C2, C3 | proposed |
| [PCA9546 STEMMA QT · c20efe](../../../oomp_project_github_adafruit_adafruit_pca9546_pcb_pca9546_stemma_qt_current/README.md#inside-the-board) | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c20efe&block=B11) | [layout_005](layout_005/README.md) | U2, C4, C2, C3 | proposed |
| [Adafruit TSC2007 · daa10f](../../../oomp_project_github_adafruit_adafruit_tsc2007_pcb_adafruit_tsc2007_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=daa10f&block=B5) | [layout_006](layout_006/README.md) | U2, C1, C2, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b9d961 B4">](circuit.svg)

Diagram from b9d961 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b9d961 | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b9d961&block=B4) |
| b9d961 | U2 · OUT | Output bypass · C1 0.1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b9d961&block=B4) |
| b9d961 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b9d961&block=B4) |
| 30c6a1 | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=30c6a1&block=B4) |
| 30c6a1 | U2 · OUT | Output bypass · C1 0.1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=30c6a1&block=B4) |
| 30c6a1 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=30c6a1&block=B4) |
| 83989f | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=83989f&block=B8) |
| 83989f | U2 · OUT | Output bypass · C1 0.1uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=83989f&block=B8) |
| 83989f | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=83989f&block=B8) |
| f2a7ab | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f2a7ab&block=B7) |
| f2a7ab | U2 · OUT | Output bypass · C1 0.1uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f2a7ab&block=B7) |
| f2a7ab | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f2a7ab&block=B7) |
| 480c7c | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480c7c&block=B8) |
| 480c7c | U2 · OUT | Output bypass · C1 0.1uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480c7c&block=B8) |
| 480c7c | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480c7c&block=B8) |
| ee9b72 | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee9b72&block=B8) |
| ee9b72 | U2 · OUT | Output bypass · C1 0.1uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee9b72&block=B8) |
| ee9b72 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee9b72&block=B8) |
| c20efe | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c20efe&block=B11) |
| c20efe | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c20efe&block=B11) |
| c20efe | U2 · OUT | Output bypass · C4 0.1uF · 3.3V to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c20efe&block=B11) |
| daa10f | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=daa10f&block=B5) |
| daa10f | U2 · OUT | Output bypass · C1 0.1uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=daa10f&block=B5) |
| daa10f | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=daa10f&block=B5) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [b9d961 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_scd_4x_pcb_adafruit_scd_41_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_6609c1`
<!-- block-examples:end -->
