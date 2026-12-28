<!-- block-examples:start -->
# Motion sensor · LIS3DH · Example 14

[functional_block_sensor_motion_lis3dh](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_c51041

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [LIS3DH Qwiic 1x1 · c51041](../../../oomp_project_github_sparkfun_spark_fun_triple_axis_acclerometer_lis3_dh_lis3dh_qwiic_1x1_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c51041&block=B4) | layout_001 | U1, C2, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c51041 B4">](circuit.svg)

Diagram from c51041 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c51041 | U1 · VDDIO | Local bypass · C1 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c51041&block=B4) |
| c51041 | U1 · VDDIO | Local bypass · C2 0.1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c51041&block=B4) |

## Components

[electronic_sensor_accelerometer_lga_16_st_lis3dhtr](https://oom.lt/electronic_sensor_accelerometer_lga_16_st_lis3dhtr), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad)

First listed board · [c51041 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_triple_axis_acclerometer_lis3_dh_lis3dh_qwiic_1x1_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_lis3dh_sparkfun_spar_c51041`
<!-- block-examples:end -->
