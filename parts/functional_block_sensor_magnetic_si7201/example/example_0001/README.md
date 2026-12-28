<!-- block-examples:start -->
# Magnetic sensor · SI7201-B-06-IV · Example 1

[functional_block_sensor_magnetic_si7201](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · soldered_electronics / sold_5a36e3

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Hall Effect Digital Output easyC · 5a36e3](../../../oomp_project_github_soldered_electronics_hall_effect_sensor_breakout_with_digital_output_easy_c_hardware_design_sensor_hall_digital_easyc_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a36e3&block=B4) | layout_001 | U1, C1, C2 | proposed |
| [Hall Effect Digital Output qwiic · 206ba1](../../../oomp_project_github_soldered_electronics_hall_effect_sensor_breakout_with_digital_output_qwiic_hardware_design_sensor_hall_digital_qwiic_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=206ba1&block=B4) | layout_001 | U1, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 5a36e3 B4">](circuit.svg)

Diagram from 5a36e3 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 5a36e3 | U1 · VDD | Local bypass · C1 0.1uF · 3V3 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a36e3&block=B4) |
| 5a36e3 | U1 · VDD | Local bypass · C2 0.1uF · 3V3 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a36e3&block=B4) |
| 206ba1 | U1 · VDD | Local bypass · C1 0.1uF · 3V3 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=206ba1&block=B4) |
| 206ba1 | U1 · VDD | Local bypass · C2 0.1uF · 3V3 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=206ba1&block=B4) |

## Components

[electronic_ic_sensor_hall_effect_sot_23_silicon_labs_si7201_b_06_iv](https://oom.lt/electronic_ic_sensor_hall_effect_sot_23_silicon_labs_si7201_b_06_iv), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [5a36e3 analysis](../../../../parts/oomp_project_github_soldered_electronics_hall_effect_sensor_breakout_with_digital_output_easy_c_hardware_design_sensor_hall_digital_easyc_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_magnetic_si7201_soldered_electronics_sold_5a36e3`
<!-- block-examples:end -->
