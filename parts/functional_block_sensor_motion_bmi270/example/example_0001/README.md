<!-- block-examples:start -->
# Motion sensor · BMI270 · Example 1

[functional_block_sensor_motion_bmi270](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_500ef7

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Qwiic 6 Do F BMI270 · 500ef7](../../../oomp_project_github_sparkfun_spark_fun_qwiic_6_do_f_bmi270_qwiic_micro_spark_fun_qwiic_6_do_f_bmi270_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=500ef7&block=B4) | layout_001 | U1, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 500ef7 B4">](circuit.svg)

Diagram from 500ef7 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 500ef7 | U1 · VDDIO | Local bypass · C1 0.1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=500ef7&block=B4) |
| 500ef7 | U1 · VDD | Local bypass · C2 0.1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=500ef7&block=B4) |

## Components

BMI270, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad)

First listed board · [500ef7 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_6_do_f_bmi270_qwiic_micro_spark_fun_qwiic_6_do_f_bmi270_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_bmi270_sparkfun_spar_500ef7`
<!-- block-examples:end -->
