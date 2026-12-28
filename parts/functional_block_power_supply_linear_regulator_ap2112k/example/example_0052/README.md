<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 52

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_bb6a49

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit QT Py ESP32 C3 · bb6a49](../../../oomp_project_github_adafruit_adafruit_qt_py_esp32_c3_pcb_adafruit_qt_py_esp32_c3_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6a49&block=B3) | layout_001 | U1, C1 | proposed |
| [Adafruit QT Py ESP32 S2 · 6a76ad](../../../oomp_project_github_adafruit_adafruit_qt_py_esp32_s2_pcb_adafruit_qt_py_esp32_s2_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a76ad&block=B3) | layout_001 | U1, C1 | proposed |
| [Adafruit QT Py ESP32 S2 u FL · 14743f](../../../oomp_project_github_adafruit_adafruit_qt_py_esp32_s2_pcb_adafruit_qt_py_esp32_s2_u_fl_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B3) | layout_001 | U1, C1 | proposed |
| [Adafruit QT Py ESP32 S3 · 3a8b43](../../../oomp_project_github_adafruit_adafruit_qt_py_esp32_s3_pcb_adafruit_qt_py_esp32_s3_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3a8b43&block=B3) | layout_001 | U1, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on bb6a49 B3">](circuit.svg)

Diagram from bb6a49 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| bb6a49 | U1 · IN | Input bypass · C1 22uF · +5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6a49&block=B3) |
| bb6a49 | U1 · OUT | Output bypass · C14 0.1uF · 3.3V to GND (inferred, 3.01 mm) | [B24](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6a49&block=B24) |
| bb6a49 | U1 · OUT | Output bypass · C6 22uF · 3.3V to GND (inferred, 1.64 mm) | [B28](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6a49&block=B28) |
| 6a76ad | U1 · IN | Input bypass · C1 22uF · +5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a76ad&block=B3) |
| 6a76ad | U1 · OUT | Output bypass · C6 22uF · 3.3V to GND (inferred, 1.64 mm) | [B33](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a76ad&block=B33) |
| 14743f | U1 · IN | Input bypass · C1 22uF · +5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B3) |
| 14743f | U1 · OUT | Output bypass · C6 22uF · 3.3V to GND (inferred, 1.64 mm) | [B34](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14743f&block=B34) |
| 3a8b43 | U1 · IN | Input bypass · C1 22uF · +5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3a8b43&block=B3) |
| 3a8b43 | U1 · OUT | Output bypass · C6 22uF · 3.3V to GND (inferred, 1.64 mm) | [B30](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3a8b43&block=B30) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad)

First listed board · [bb6a49 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_qt_py_esp32_c3_pcb_adafruit_qt_py_esp32_c3_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_bb6a49`
<!-- block-examples:end -->
