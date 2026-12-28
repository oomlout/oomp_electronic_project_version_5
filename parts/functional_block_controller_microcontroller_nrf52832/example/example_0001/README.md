<!-- block-examples:start -->
# Microcontroller · NRF52832 · Example 1

[functional_block_controller_microcontroller_nrf52832](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_f552a2

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [sparkfun nrf52832 breakout · f552a2](../../../oomp_project_github_sparkfun_n_rf52832_breakout_sparkfun_nrf52832_breakout_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f552a2&block=B6) | layout_001 | U2, C15, C16, C3, C6, C5, C17, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on f552a2 B6">](circuit.svg)

Diagram from f552a2 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| f552a2 | U2 · VDD | Local bypass · C15 0.1uF · VDD to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f552a2&block=B6) |
| f552a2 | U2 · VDD | Local bypass · C16 0.1uF · VDD to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f552a2&block=B6) |
| f552a2 | U2 · VDD | Local bypass · C17 4.7uF · VDD to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f552a2&block=B6) |

## Components

NRF52832, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0402_100_pico_farad](https://oom.lt/electronic_capacitor_0402_100_pico_farad), [electronic_capacitor_0603_4_7_micro_farad](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad), DNP

First listed board · [f552a2 analysis](../../../../parts/oomp_project_github_sparkfun_n_rf52832_breakout_sparkfun_nrf52832_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_nrf52832_sparkfun_spar_f552a2`
<!-- block-examples:end -->
