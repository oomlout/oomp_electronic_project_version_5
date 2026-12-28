<!-- block-examples:start -->
# Thermal sensor · AMG8833 · Example 3

[functional_block_sensor_thermal_infrared_array_amg8833](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_af4803

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit AMG8833 Feather Wing · af4803](../../../oomp_project_github_adafruit_adafruit_amg8833_breakout_pcb_adafruit_amg8833_feather_wing_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af4803&block=B1) | layout_001 | U1, C3, R1, C4, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on af4803 B1">](circuit.svg)

Diagram from af4803 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| af4803 | U1 · VDD | Local bypass · C6 0.1uF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af4803&block=B1) |

## Components

AMG8833, [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad), [electronic_resistor_0805_22_ohm](https://oom.lt/electronic_resistor_0805_22_ohm), [electronic_capacitor_0805_2_2_micro_farad](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad), [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad)

First listed board · [af4803 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_amg8833_breakout_pcb_adafruit_amg8833_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_thermal_infrared_array_amg8833_adafruit_adaf_af4803`
<!-- block-examples:end -->
