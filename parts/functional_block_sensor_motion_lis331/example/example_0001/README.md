<!-- block-examples:start -->
# Motion sensor · LIS331 · Example 1

[functional_block_sensor_motion_lis331](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_e5d0f9

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Tri Axis Accel Breakout LIS331 · e5d0f9](../../../oomp_project_github_sparkfun_triple_axis_accelerometer_breakout_lis331_spark_fun_tri_axis_accel_breakout_lis331_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e5d0f9&block=B1) | layout_001 | U1, C2, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e5d0f9 B1">](circuit.svg)

Diagram from e5d0f9 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e5d0f9 | U1 · VDD | Local bypass · C1 10uF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e5d0f9&block=B1) |
| e5d0f9 | U1 · VDD | Local bypass · C2 0.1uF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e5d0f9&block=B1) |

## Components

LIS331, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad)

First listed board · [e5d0f9 analysis](../../../../parts/oomp_project_github_sparkfun_triple_axis_accelerometer_breakout_lis331_spark_fun_tri_axis_accel_breakout_lis331_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_lis331_sparkfun_spar_e5d0f9`
<!-- block-examples:end -->
