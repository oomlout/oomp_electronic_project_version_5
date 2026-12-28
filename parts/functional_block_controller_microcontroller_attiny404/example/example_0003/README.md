<!-- block-examples:start -->
# Microcontroller · ATTINY404-SSNR · Example 3

[functional_block_controller_microcontroller_attiny404](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · soldered_electronics / sold_c34e50_b3

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [PIR Movement Sensor easyC · c34e50](../../../oomp_project_github_soldered_electronics_pir_movement_sensor_board_with_easy_c_hardware_design_sensor_pir_movement_easyc_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c34e50&block=B3) | layout_001 | U3, C3 | proposed |
| [PIR Movement Sensor qwiic · 177d20](../../../oomp_project_github_soldered_electronics_pir_movement_sensor_board_qwiic_hardware_design_sensor_pir_movement_qwiic_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=177d20&block=B3) | layout_001 | U3, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c34e50 B3">](circuit.svg)

Diagram from c34e50 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c34e50 | U3 · VDD | Local bypass · C3 100n · 3V3 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c34e50&block=B3) |
| 177d20 | U3 · VDD | Local bypass · C3 100n · 3V3 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=177d20&block=B3) |

## Components

[electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny404_ssnr](https://oom.lt/electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny404_ssnr), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [c34e50 analysis](../../../../parts/oomp_project_github_soldered_electronics_pir_movement_sensor_board_with_easy_c_hardware_design_sensor_pir_movement_easyc_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_attiny404_soldered_electronics_sold_c34e50_b3`
<!-- block-examples:end -->
