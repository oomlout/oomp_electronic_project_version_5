<!-- block-examples:start -->
# Microcontroller · ATTINY404-SSNR · Example 4

[functional_block_controller_microcontroller_avr_attiny404](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · soldered_electronics / sold_4bd1af

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [MQ135 Breakout qwiic · 4bd1af](../../../oomp_project_github_soldered_electronics_air_quality_sensor_mq135_breakout_qwiic_hardware_design_sensor_gas_mq135_qwiic_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4bd1af&block=B3) | layout_001 | U4, C4 | proposed |
| [MQ135 Breakout easyC · 5aa5b4](../../../oomp_project_github_soldered_electronics_air_quality_sensor_mq135_breakout_with_easy_c_hardware_design_sensor_gas_mq135_easyc_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aa5b4&block=B3) | layout_001 | U4, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 4bd1af B3">](circuit.svg)

Diagram from 4bd1af · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 4bd1af | U4 · VDD | Local bypass · C4 100n · 5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4bd1af&block=B3) |
| 5aa5b4 | U4 · VDD | Local bypass · C4 100n · 5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5aa5b4&block=B3) |

## Components

[electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny404_ssnr](https://oom.lt/electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny404_ssnr), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [4bd1af analysis](../../../../parts/oomp_project_github_soldered_electronics_air_quality_sensor_mq135_breakout_qwiic_hardware_design_sensor_gas_mq135_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_avr_attiny404_soldered_electronics_sold_4bd1af`
<!-- block-examples:end -->
