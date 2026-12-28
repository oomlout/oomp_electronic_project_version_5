<!-- block-examples:start -->
# Microcontroller · ATTINY404-SSNR · Example 1

[functional_block_controller_microcontroller_avr_attiny404](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · soldered_electronics / sold_03080f

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Ultrasonic Sensor easyC · 03080f](../../../oomp_project_github_soldered_electronics_ultrasonic_sensor_with_easy_c_hardware_design_sensor_ultrasonic_easyc_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03080f&block=B4) | layout_001 | U1, C1 | proposed |
| [Ultrasonic Sensor qwiic · ff2e08](../../../oomp_project_github_soldered_electronics_ultrasonic_sensor_qwiic_hardware_design_sensor_ultrasonic_qwiic_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff2e08&block=B4) | layout_001 | U1, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 03080f B4">](circuit.svg)

Diagram from 03080f · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 03080f | U1 · VDD | Local bypass · C1 100n · 3V3 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03080f&block=B4) |
| ff2e08 | U1 · VDD | Local bypass · C1 100n · 3V3 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff2e08&block=B4) |

## Components

[electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny404_ssnr](https://oom.lt/electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny404_ssnr), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [03080f analysis](../../../../parts/oomp_project_github_soldered_electronics_ultrasonic_sensor_with_easy_c_hardware_design_sensor_ultrasonic_easyc_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_avr_attiny404_soldered_electronics_sold_03080f`
<!-- block-examples:end -->
