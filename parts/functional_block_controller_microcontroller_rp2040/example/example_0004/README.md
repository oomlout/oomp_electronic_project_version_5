<!-- block-examples:start -->
# Microcontroller · RP2040_QFN56 · Example 4

[functional_block_controller_microcontroller_rp2040](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_16958c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Macro Pad 2040 · 16958c](../../../oomp_project_github_adafruit_adafruit_macro_pad_rp2040_pcb_adafruit_macro_pad_2040_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B9) | layout_001 | IC3, C10, C3, C4, C11 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 16958c B9">](circuit.svg)

Diagram from 16958c · B9. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 16958c | IC3 · DVDD | Local bypass · C11 1uF · 1.2V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B9) |
| 16958c | IC3 · DVDD | Local bypass · C3 0.1uF · 1.2V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B9) |
| 16958c | IC3 · DVDD | Local bypass · C4 0.1uF · 1.2V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16958c&block=B9) |

## Components

[electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [16958c analysis](../../../../parts/oomp_project_github_adafruit_adafruit_macro_pad_rp2040_pcb_adafruit_macro_pad_2040_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_rp2040_adafruit_adaf_16958c`
<!-- block-examples:end -->
