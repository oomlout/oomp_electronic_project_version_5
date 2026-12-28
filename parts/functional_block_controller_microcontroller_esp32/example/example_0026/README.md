<!-- block-examples:start -->
# Microcontroller · ESP32-C3FH4 · Example 26

[functional_block_controller_microcontroller_esp32](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_bb6a49

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit QT Py ESP32 C3 · bb6a49](../../../oomp_project_github_adafruit_adafruit_qt_py_esp32_c3_pcb_adafruit_qt_py_esp32_c3_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6a49&block=B2) | layout_001 | U2, C11, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on bb6a49 B2">](circuit.svg)

Diagram from bb6a49 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| bb6a49 | U2 · VDDA | Local bypass · C15 1uF · 3.3V to GND (inferred, 0.98 mm) | [B26](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6a49&block=B26) |
| bb6a49 | U2 · VDDA | Local bypass · C16 0.01uF · 3.3V to GND (inferred, 1.11 mm) | [B22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6a49&block=B22) |
| bb6a49 | U2 · VDDA | Local bypass · C8 22uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb6a49&block=B2) |

## Components

ESP32-C3FH4, [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad)

First listed board · [bb6a49 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_qt_py_esp32_c3_pcb_adafruit_qt_py_esp32_c3_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_esp32_adafruit_adaf_bb6a49`
<!-- block-examples:end -->
