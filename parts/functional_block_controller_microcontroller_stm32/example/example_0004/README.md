<!-- block-examples:start -->
# STM32F030 control · STM32F030F4Px · Example 4

[functional_block_controller_microcontroller_stm32](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · jana_marie / jana_8e0110

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [mini-motor-controller · 8e0110](../../../oomp_project_github_jana_marie_mini_motor_controller_mini_motor_controller_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0110&block=B1) | layout_001 | U2, R7, R8, C3, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 8e0110 B1">](circuit.svg)

Diagram from 8e0110 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 8e0110 | U2 · VDD | Local bypass · C5 100n · +3V3 to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e0110&block=B1) |

## Components

STM32F030F4Px, DNP, [electronic_resistor_0402_5100_ohm](https://oom.lt/electronic_resistor_0402_5100_ohm), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad)

First listed board · [8e0110 analysis](../../../../parts/oomp_project_github_jana_marie_mini_motor_controller_mini_motor_controller_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_stm32_jana_marie_jana_8e0110`
<!-- block-examples:end -->
