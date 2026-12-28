<!-- block-examples:start -->
# Magnetic sensor · SI7211-B-00-IV · Example 2

[functional_block_sensor_magnetic_si7211](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · soldered_electronics / sold_abde34

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Hall Effect Analog Output easyC · abde34](../../../oomp_project_github_soldered_electronics_hall_effect_sensor_breakout_with_analog_output_easy_c_hardware_design_sensor_hall_analog_easyc_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abde34&block=B4) | layout_001 | U1, C1, C2 | proposed |
| [Hall Effect Analog Output qwiic · 57dea1](../../../oomp_project_github_soldered_electronics_hall_effect_sensor_breakout_with_analog_output_qwiic_hardware_design_sensor_hall_analog_qwiic_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=57dea1&block=B4) | layout_001 | U1, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on abde34 B4">](circuit.svg)

Diagram from abde34 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| abde34 | U1 · VDD | Local bypass · C1 0.1uF · 3V3 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abde34&block=B4) |
| abde34 | U1 · VDD | Local bypass · C2 0.1uF · 3V3 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abde34&block=B4) |
| 57dea1 | U1 · VDD | Local bypass · C1 0.1uF · 3V3 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=57dea1&block=B4) |
| 57dea1 | U1 · VDD | Local bypass · C2 0.1uF · 3V3 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=57dea1&block=B4) |

## Components

[electronic_ic_sensor_hall_effect_sot_23_5_silicon_labs_si7211_b_00_iv](https://oom.lt/electronic_ic_sensor_hall_effect_sot_23_5_silicon_labs_si7211_b_00_iv), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [abde34 analysis](../../../../parts/oomp_project_github_soldered_electronics_hall_effect_sensor_breakout_with_analog_output_easy_c_hardware_design_sensor_hall_analog_easyc_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_magnetic_si7211_soldered_electronics_sold_abde34`
<!-- block-examples:end -->
