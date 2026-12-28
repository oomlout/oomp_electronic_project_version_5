<!-- block-examples:start -->
# Comparator · LM393 · Example 1

[functional_block_analog_comparator_adjustable_lm393](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · soldered_electronics / sold_5a084e

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Simple Fire Sensor · 5a084e](../../../oomp_project_github_soldered_electronics_simple_fire_sensor_board_hardware_design_sensor_fire_simple_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a084e&block=B1) | layout_001 | U1, R4, R2, C1, C2 | proposed |
| [Simple Light Sensor · 0924a4](../../../oomp_project_github_soldered_electronics_simple_light_sensor_board_hardware_design_sensor_light_simple_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0924a4&block=B1) | layout_001 | U1, R4, R2, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 5a084e B1">](circuit.svg)

Diagram from 5a084e · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 5a084e | U1 · VCC | Local bypass · C2 0.1uF · 5V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a084e&block=B1) |
| 0924a4 | U1 · VCC | Local bypass · C2 0.1uF · 5V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0924a4&block=B1) |

## Components

[electronic_ic_logic_comparator_soic_8_lm393](https://oom.lt/electronic_ic_logic_comparator_soic_8_lm393), tc33x-2-103e, [electronic_resistor_0603_10000_ohm](https://oom.lt/electronic_resistor_0603_10000_ohm), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [5a084e analysis](../../../../parts/oomp_project_github_soldered_electronics_simple_fire_sensor_board_hardware_design_sensor_fire_simple_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_analog_comparator_adjustable_lm393_soldered_electronics_sold_5a084e`
<!-- block-examples:end -->
