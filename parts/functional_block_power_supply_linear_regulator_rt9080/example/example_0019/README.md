<!-- block-examples:start -->
# Linear regulator · RT9080-1.8V · Example 19

[functional_block_power_supply_linear_regulator_rt9080](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_7024c6

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SparkFun Spectral Sensor - AS7343 (Qwiic) · 7024c6](../../../oomp_project_github_sparkfun_spark_fun_spectral_sensor_breakout_as7343_qwiic_spark_fun_as7343_qwiic_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7024c6&block=B6) | layout_001 | U1, C1, C2, C5, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 7024c6 B6">](circuit.svg)

Diagram from 7024c6 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 7024c6 | U1 · VIN | Input bypass · C2 0.1uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7024c6&block=B6) |
| 7024c6 | U1 · VIN | Input bypass · C5 4.7uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7024c6&block=B6) |
| 7024c6 | U1 · VOUT | Output bypass · C1 0.1uF · 1.8V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7024c6&block=B6) |
| 7024c6 | U1 · VOUT | Output bypass · C6 4.7uF · 1.8V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7024c6&block=B6) |

## Components

RT9080-1.8V, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_4_7_micro_farad](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad), [electronic_capacitor_0603_4_7_micro_farad](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad)

First listed board · [7024c6 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_spectral_sensor_breakout_as7343_qwiic_spark_fun_as7343_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_rt9080_sparkfun_spar_7024c6`
<!-- block-examples:end -->
