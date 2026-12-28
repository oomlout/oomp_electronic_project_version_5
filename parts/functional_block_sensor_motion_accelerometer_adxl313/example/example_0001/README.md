<!-- block-examples:start -->
# Motion sensor · ADXL313 · Example 1

[functional_block_sensor_motion_accelerometer_adxl313](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_fa6d88

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SparkFun Qwiic ADXL313 · fa6d88](../../../oomp_project_github_sparkfun_spark_fun_qwiic_adxl313_spark_fun_qwiic_adxl313_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa6d88&block=B2) | layout_001 | U1, C2, C4, R6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on fa6d88 B2">](circuit.svg)

Diagram from fa6d88 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| fa6d88 | U1 · VDD | Local bypass · C2 10uF · Net-(C2-+) to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa6d88&block=B2) |
| fa6d88 | U1 · VDD | Local bypass · C4 0.1uF · Net-(C2-+) to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa6d88&block=B2) |

## Components

ADXL313, 10uF, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_resistor_0603_0_ohm](https://oom.lt/electronic_resistor_0603_0_ohm)

First listed board · [fa6d88 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_adxl313_spark_fun_qwiic_adxl313_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_accelerometer_adxl313_sparkfun_spar_fa6d88`
<!-- block-examples:end -->
