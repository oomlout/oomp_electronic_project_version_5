<!-- block-examples:start -->
# Microcontroller · ATTINY1604-SSNR · Example 1

[functional_block_controller_microcontroller_attiny1604](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · soldered_electronics / sold_a40f06

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [L86-M33 GNSS easyC · a40f06](../../../oomp_project_github_soldered_electronics_gnss_gps_l86_m33_breakout_with_easy_c_hardware_design_sensor_gnss_l86m33_easyc_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a40f06&block=B7) | layout_001 | U5, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on a40f06 B7">](circuit.svg)

Diagram from a40f06 · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| a40f06 | U5 · VDD | Local bypass · C3 10u · 3V3 to GND (inferred, 3.09 mm) | [B15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a40f06&block=B15) |
| a40f06 | U5 · VDD | Local bypass · C5 100n · 3V3 to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a40f06&block=B7) |

## Components

[electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny1604_ssnr](https://oom.lt/electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny1604_ssnr), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [a40f06 analysis](../../../../parts/oomp_project_github_soldered_electronics_gnss_gps_l86_m33_breakout_with_easy_c_hardware_design_sensor_gnss_l86m33_easyc_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_attiny1604_soldered_electronics_sold_a40f06`
<!-- block-examples:end -->
