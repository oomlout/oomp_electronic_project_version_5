<!-- block-examples:start -->
# Motion sensor · 9DoF IMU · Example 3

[functional_block_sensor_motion_icm20948](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_97405e

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun IMU Breakout ICM 20948 · 97405e](../../../oomp_project_github_sparkfun_spark_fun_qwiic_9_do_f_imu_breakout_spark_fun_imu_breakout_icm_20948_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97405e&block=B1) | layout_001 | U2, C2, C1, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 97405e B1">](circuit.svg)

Diagram from 97405e · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 97405e | U2 · VDDIO | Local bypass · C1 1.0uF · 1.8V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97405e&block=B1) |
| 97405e | U2 · VDDIO | Local bypass · C2 0.1uF · 1.8V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97405e&block=B1) |

## Components

9DoF IMU, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [97405e analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_9_do_f_imu_breakout_spark_fun_imu_breakout_icm_20948_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_icm20948_sparkfun_spar_97405e`
<!-- block-examples:end -->
