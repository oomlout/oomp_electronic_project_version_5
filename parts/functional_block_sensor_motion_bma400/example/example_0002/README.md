<!-- block-examples:start -->
# Motion sensor · BMA400 · Example 2

[functional_block_sensor_motion_bma400](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_9fceb1

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Qwiic Micro Accelerometer BMA400 · 9fceb1](../../../oomp_project_github_sparkfun_spark_fun_qwiic_accelerometer_bma400_spark_fun_qwiic_micro_accelerometer_bma400_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9fceb1&block=B4) | layout_001 | U1, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 9fceb1 B4">](circuit.svg)

Diagram from 9fceb1 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 9fceb1 | U1 · VDDIO | Local bypass · C1 0.1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9fceb1&block=B4) |
| 9fceb1 | U1 · VDD | Local bypass · C2 0.1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9fceb1&block=B4) |

## Components

BMA400, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad)

First listed board · [9fceb1 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_accelerometer_bma400_spark_fun_qwiic_micro_accelerometer_bma400_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_bma400_sparkfun_spar_9fceb1`
<!-- block-examples:end -->
