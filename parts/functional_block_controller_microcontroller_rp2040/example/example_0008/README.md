<!-- block-examples:start -->
# Microcontroller · RP2040_QFN56 · Example 8

[functional_block_controller_microcontroller_rp2040](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_358d68

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Feather RP2040 USB Host · 358d68](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_usb_host_pcb_adafruit_feather_rp2040_usb_host_current/README.md#inside-the-board) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B12) | layout_001 | IC1, C13, C18, C6, C7, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 358d68 B12">](circuit.svg)

Diagram from 358d68 · B12. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 358d68 | IC1 · DVDD | Local bypass · C18 0.1uF · 1.2V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B12) |
| 358d68 | IC1 · DVDD | Local bypass · C6 0.1uF · 1.2V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B12) |
| 358d68 | IC1 · DVDD | Local bypass · C7 0.1uF · 1.2V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B12) |
| 358d68 | IC1 · DVDD | Local bypass · C8 1uF/25V · 1.2V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B12) |

## Components

[electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [358d68 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_feather_rp2040_usb_host_pcb_adafruit_feather_rp2040_usb_host_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_rp2040_adafruit_adaf_358d68`
<!-- block-examples:end -->
