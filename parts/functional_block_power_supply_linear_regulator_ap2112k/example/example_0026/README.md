<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 26

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_5fe10d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit CH552 QT Py · 5fe10d](../../../oomp_project_github_adafruit_adafruit_ch552_qt_py_pcb_adafruit_ch552_qt_py_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fe10d&block=B6) | [layout_001](layout_001/README.md) | U1, C1, C3 | proposed |
| [Adafruit QT Py CH32 V203 · 6cb89c](../../../oomp_project_github_adafruit_adafruit_qt_py_ch32_v203_pcb_adafruit_qt_py_ch32_v203_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb89c&block=B6) | [layout_002](layout_002/README.md) | U1, C1, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 5fe10d B6">](circuit.svg)

Diagram from 5fe10d · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 5fe10d | U1 · IN | Input bypass · C1 10uF · +5V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fe10d&block=B6) |
| 5fe10d | U1 · IN | Input bypass · C3 1uF · +5V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fe10d&block=B6) |
| 5fe10d | U1 · OUT | Output bypass · C8 10uF · 3.3V to GND (inferred, 1.83 mm) | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fe10d&block=B11) |
| 6cb89c | U1 · IN | Input bypass · C1 10uF · +5V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb89c&block=B6) |
| 6cb89c | U1 · IN | Input bypass · C3 1uF · +5V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb89c&block=B6) |
| 6cb89c | U1 · OUT | Output bypass · C8 10uF · 3.3V to GND (inferred, 1.84 mm) | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6cb89c&block=B11) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [5fe10d analysis](../../../../parts/oomp_project_github_adafruit_adafruit_ch552_qt_py_pcb_adafruit_ch552_qt_py_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_5fe10d`
<!-- block-examples:end -->
