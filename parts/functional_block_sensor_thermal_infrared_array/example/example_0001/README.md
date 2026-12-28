<!-- block-examples:start -->
# Thermal sensor · GRIDEYE · Example 1

[functional_block_sensor_thermal_infrared_array](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_951184

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Qwiic Grideye · 951184](../../../oomp_project_github_sparkfun_qwiic_grideye_qwiic_grideye_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=951184&block=B1) | layout_001 | U2, C1, R1, C2, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 951184 B1">](circuit.svg)

Diagram from 951184 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 951184 | U2 · DVDD | Local bypass · C2 2.2uF · Net-(U2-DVDD) to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=951184&block=B1) |
| 951184 | U2 · VDD | Local bypass · C4 0.1uF · 3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=951184&block=B1) |

## Components

GRIDEYE, [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_resistor_0603_20_ohm](https://oom.lt/electronic_resistor_0603_20_ohm), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [951184 analysis](../../../../parts/oomp_project_github_sparkfun_qwiic_grideye_qwiic_grideye_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_thermal_infrared_array_sparkfun_spar_951184`
<!-- block-examples:end -->
