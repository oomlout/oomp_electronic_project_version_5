<!-- block-examples:start -->
# Environmental sensor · SCD40/1 · Example 1

[functional_block_sensor_environmental_scd4x](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_31610c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Qwiic CO2 Sensor SCD40 · 31610c](../../../oomp_project_github_sparkfun_spark_fun_qwiic_co2_sensor_scd4_x_spark_fun_qwiic_co2_sensor_scd40_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31610c&block=B4) | layout_001 | U1, C1, C2 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 31610c B4">](circuit.svg)

Diagram from 31610c · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 31610c | U1 · VDD | Local bypass · C1 0.1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31610c&block=B4) |
| 31610c | U1 · VDD | Local bypass · C2 4.7uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31610c&block=B4) |

## Components

SCD40/1, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_4_7_micro_farad](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad)

First listed board · [31610c analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_co2_sensor_scd4_x_spark_fun_qwiic_co2_sensor_scd40_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_environmental_scd4x_sparkfun_spar_31610c`
<!-- block-examples:end -->
