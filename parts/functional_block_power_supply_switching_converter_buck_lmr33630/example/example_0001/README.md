<!-- block-examples:start -->
# Switching converter · LMR33630 · Example 1

[functional_block_power_supply_switching_converter_buck_lmr33630](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_893dfb

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Qwiic Bus Midpoint · 893dfb](../../../oomp_project_github_sparkfun_qwiic_bus_mid_point_spark_fun_qwiic_bus_midpoint_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=893dfb&block=B2) | layout_001 | U3, L2, R1, R2, R3, C5, C6, C7, C8, C9, C10, C11, C12, C15 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 893dfb B2">](circuit.svg)

Diagram from 893dfb · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 893dfb | U3 · VIN | Input bypass · C12 100uF · VREG_IN to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=893dfb&block=B2) |
| 893dfb | U3 · VIN | Input bypass · C15 0.22uF · VREG_IN to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=893dfb&block=B2) |
| 893dfb | U3 · VIN | Input bypass · C6 4.7uF · VREG_IN to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=893dfb&block=B2) |
| 893dfb | U3 · VIN | Input bypass · C7 4.7uF · VREG_IN to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=893dfb&block=B2) |
| 893dfb | U3 · VIN | Input bypass · C8 0.22uF · VREG_IN to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=893dfb&block=B2) |
| 893dfb | U3 · VCC | Local bypass · C5 1.0uF · Net-(U3-VCC) to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=893dfb&block=B2) |

## Components

LMR33630, 2.2uH, [electronic_resistor_0603_100000_ohm](https://oom.lt/electronic_resistor_0603_100000_ohm), [electronic_resistor_0603_43000_ohm](https://oom.lt/electronic_resistor_0603_43000_ohm), [electronic_resistor_0603_100000_ohm](https://oom.lt/electronic_resistor_0603_100000_ohm), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0805_4_7_micro_farad](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad), [electronic_capacitor_0805_4_7_micro_farad](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad), [electronic_capacitor_0603_220_nano_farad](https://oom.lt/electronic_capacitor_0603_220_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), 22uF, 22uF, 100uF, [electronic_capacitor_0603_220_nano_farad](https://oom.lt/electronic_capacitor_0603_220_nano_farad)

First listed board · [893dfb analysis](../../../../parts/oomp_project_github_sparkfun_qwiic_bus_mid_point_spark_fun_qwiic_bus_midpoint_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_buck_lmr33630_sparkfun_spar_893dfb`
<!-- block-examples:end -->
