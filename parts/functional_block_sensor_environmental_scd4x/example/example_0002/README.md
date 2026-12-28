<!-- block-examples:start -->
# Environmental sensor · SCD40/1 · Example 2

[functional_block_sensor_environmental_scd4x](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_a4c0ba

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Qwiic CO2 Sensor SCD41 · a4c0ba](../../../oomp_project_github_sparkfun_spark_fun_qwiic_co2_sensor_scd4_x_spark_fun_qwiic_co2_sensor_scd41_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a4c0ba&block=B4) | layout_001 | U1, C1, C2 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on a4c0ba B4">](circuit.svg)

Diagram from a4c0ba · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| a4c0ba | U1 · VDD | Local bypass · C1 0.1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a4c0ba&block=B4) |
| a4c0ba | U1 · VDD | Local bypass · C2 4.7uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a4c0ba&block=B4) |

## Components

SCD40/1, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_4_7_micro_farad](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad)

First listed board · [a4c0ba analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_co2_sensor_scd4_x_spark_fun_qwiic_co2_sensor_scd41_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_environmental_scd4x_sparkfun_spar_a4c0ba`
<!-- block-examples:end -->
