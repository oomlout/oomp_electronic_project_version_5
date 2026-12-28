<!-- block-examples:start -->
# Motion sensor · BMI330 · Example 1

[functional_block_sensor_motion_bmi330](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_130274

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SparkFun 6DoF IMU Breakout - BMI330 (Qwiic) · 130274](../../../oomp_project_github_sparkfun_spark_fun_qwiic_imu_bmi330_spark_fun_qwiic_imu_bmi330_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=130274&block=B4) | layout_001 | U1, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 130274 B4">](circuit.svg)

Diagram from 130274 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 130274 | U1 · VDD | Local bypass · C3 0.1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=130274&block=B4) |
| 130274 | U1 · VDDIO | Local bypass · C4 0.1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=130274&block=B4) |

## Components

BMI330, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [130274 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_imu_bmi330_spark_fun_qwiic_imu_bmi330_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_bmi330_sparkfun_spar_130274`
<!-- block-examples:end -->
