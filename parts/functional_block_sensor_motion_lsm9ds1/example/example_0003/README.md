<!-- block-examples:start -->
# Motion sensor · LSM9DS1 · Example 3

[functional_block_sensor_motion_lsm9ds1](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_5be4aa

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun 9 Do F Sensor Stick · 5be4aa](../../../oomp_project_github_sparkfun_9_dof_sensor_stick_spark_fun_9_do_f_sensor_stick_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5be4aa&block=B2) | layout_001 | U1, C2, C3, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 5be4aa B2">](circuit.svg)

Diagram from 5be4aa · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 5be4aa | U1 · VDD | Local bypass · C1 10uF · VDD to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5be4aa&block=B2) |
| 5be4aa | U1 · VDD | Local bypass · C2 0.1uF · VDD to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5be4aa&block=B2) |
| 5be4aa | U1 · VDDIO | Local bypass · C3 0.1uF · VDD to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5be4aa&block=B2) |

## Components

LSM9DS1, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad)

First listed board · [5be4aa analysis](../../../../parts/oomp_project_github_sparkfun_9_dof_sensor_stick_spark_fun_9_do_f_sensor_stick_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_lsm9ds1_sparkfun_spar_5be4aa`
<!-- block-examples:end -->
