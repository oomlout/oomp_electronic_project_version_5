<!-- block-examples:start -->
# Microcontroller · STM32F103C8Tx · Example 1

[functional_block_controller_microcontroller_stm32f103c8tx](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · hanqaqa / hanq_d245e1

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [STM32F103 Bluepill · d245e1](../../../oomp_project_github_hanqaqa_easyduino_stm32f103_bluepill_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d245e1&block=B6) | layout_001 | U2, C2, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on d245e1 B6">](circuit.svg)

Diagram from d245e1 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| d245e1 | U2 · VDD | Local bypass · C1 100nF · +3.3V to GND (inferred, 1.71 mm) | [B17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d245e1&block=B17) |
| d245e1 | U2 · VDDA | Local bypass · C2 100nF · +3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d245e1&block=B6) |
| d245e1 | U2 · VDD | Local bypass · C3 100nF · +3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d245e1&block=B6) |
| d245e1 | U2 · VDD | Local bypass · C4 1uF · +3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d245e1&block=B6) |

## Components

[electronic_ic_microcontroller_stm32_lqfp_48_st_stm32f103c8tx](https://oom.lt/electronic_ic_microcontroller_stm32_lqfp_48_st_stm32f103c8tx), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [d245e1 analysis](../../../../parts/oomp_project_github_hanqaqa_easyduino_stm32f103_bluepill_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_stm32f103c8tx_hanqaqa_hanq_d245e1`
<!-- block-examples:end -->
