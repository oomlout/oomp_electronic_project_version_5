<!-- block-examples:start -->
# Microcontroller · ATTINY404-SSNR · Example 2

[functional_block_controller_microcontroller_avr_attiny404](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · soldered_electronics / sold_0b3ba5

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [HX711 Load Cell easyC · 0b3ba5](../../../oomp_project_github_soldered_electronics_load_cell_ampfilier_hx711_board_with_easy_c_hardware_design_sensor_load_cell_hx711_easyc_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b3ba5&block=B5) | layout_001 | U2, C7 | proposed |
| [HX711 Load Cell qwiic · 29ad9a](../../../oomp_project_github_soldered_electronics_load_cell_ampfilier_hx711_board_qwiic_hardware_design_sensor_load_cell_hx711_qwiic_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=29ad9a&block=B5) | layout_001 | U2, C7 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 0b3ba5 B5">](circuit.svg)

Diagram from 0b3ba5 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 0b3ba5 | U2 · VDD | Local bypass · C7 0.1uF · 3V3 to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b3ba5&block=B5) |
| 29ad9a | U2 · VDD | Local bypass · C7 0.1uF · 3V3 to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=29ad9a&block=B5) |

## Components

[electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny404_ssnr](https://oom.lt/electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny404_ssnr), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [0b3ba5 analysis](../../../../parts/oomp_project_github_soldered_electronics_load_cell_ampfilier_hx711_board_with_easy_c_hardware_design_sensor_load_cell_hx711_easyc_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_avr_attiny404_soldered_electronics_sold_0b3ba5`
<!-- block-examples:end -->
