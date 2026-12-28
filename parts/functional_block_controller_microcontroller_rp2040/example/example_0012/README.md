<!-- block-examples:start -->
# Microcontroller · RP2040_QFN56 · Example 12

[functional_block_controller_microcontroller_rp2040](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_68dfdc

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit QT Py RP2040 · 68dfdc](../../../oomp_project_github_adafruit_adafruit_qt_py_rp2040_pcb_adafruit_qt_py_rp2040_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=68dfdc&block=B5) | layout_001 | IC2, C11, C7, C8, C10, C12 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 68dfdc B5">](circuit.svg)

Diagram from 68dfdc · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 68dfdc | IC2 · DVDD | Local bypass · C11 0.1uF · 1.2V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=68dfdc&block=B5) |
| 68dfdc | IC2 · DVDD | Local bypass · C12 1uF · 1.2V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=68dfdc&block=B5) |
| 68dfdc | IC2 · DVDD | Local bypass · C7 0.1uF · 1.2V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=68dfdc&block=B5) |

## Components

[electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [68dfdc analysis](../../../../parts/oomp_project_github_adafruit_adafruit_qt_py_rp2040_pcb_adafruit_qt_py_rp2040_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_rp2040_adafruit_adaf_68dfdc`
<!-- block-examples:end -->
