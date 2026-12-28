<!-- block-examples:start -->
# Motion sensor · LSM6DS0 · Example 1

[functional_block_sensor_motion_lsm6ds0](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_f4b591_b4

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun 6 Do F LSM6 DSO · f4b591](../../../oomp_project_github_sparkfun_spark_fun_qwiic_6_do_f_lsm6_dso_spark_fun_6_do_f_lsm6_dso_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4b591&block=B4) | layout_001 | U1, C3, C4 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on f4b591 B4">](circuit.svg)

Diagram from f4b591 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| f4b591 | U1 · VDD | Local bypass · C3 0.1uF · VDD to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4b591&block=B4) |
| f4b591 | U1 · VDDIO | Local bypass · C4 0.1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4b591&block=B4) |

## Components

LSM6DS0, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [f4b591 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_6_do_f_lsm6_dso_spark_fun_6_do_f_lsm6_dso_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_lsm6ds0_sparkfun_spar_f4b591_b4`
<!-- block-examples:end -->
