<!-- block-examples:start -->
# STM32F103 controller · STM32F103C8Tx · Example 2

[functional_block_controller_microcontroller_stm32](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · devnithw / devn_7ba59d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [stm32_board · 7ba59d](../../../oomp_project_github_devnithw_stm32_devboard_stm32_board_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ba59d&block=B1) | layout_001 | U2, C3, C4, C5, C6, C7, C10, C11, FB1, C8, C9 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 7ba59d B1">](circuit.svg)

Diagram from 7ba59d · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 7ba59d | U2 · VDD | Local bypass · C10 1u · +3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ba59d&block=B1) |
| 7ba59d | U2 · VDD | Local bypass · C3 10u · +3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ba59d&block=B1) |
| 7ba59d | U2 · VBAT | Local bypass · C4 100n · +3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ba59d&block=B1) |
| 7ba59d | U2 · VDD | Local bypass · C5 100n · +3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ba59d&block=B1) |
| 7ba59d | U2 · VDD | Local bypass · C6 100n · +3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ba59d&block=B1) |
| 7ba59d | U2 · VDD | Local bypass · C7 100n · +3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ba59d&block=B1) |
| 7ba59d | U2 · VDDA | Local bypass · C8 10n · +3.3VA to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ba59d&block=B1) |
| 7ba59d | U2 · VDDA | Local bypass · C9 1u · +3.3VA to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ba59d&block=B1) |

## Components

[electronic_ic_microcontroller_stm32_lqfp_48_st_stm32f103c8tx](https://oom.lt/electronic_ic_microcontroller_stm32_lqfp_48_st_stm32f103c8tx), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_ferrite_bead_0603_600_ohm_500_milliamp](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp), [electronic_capacitor_0402_10_nano_farad](https://oom.lt/electronic_capacitor_0402_10_nano_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [7ba59d analysis](../../../../parts/oomp_project_github_devnithw_stm32_devboard_stm32_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_stm32_devnithw_devn_7ba59d`
<!-- block-examples:end -->
