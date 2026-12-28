<!-- block-examples:start -->
# Motion sensor · H3LIS331DL · Example 1

[functional_block_sensor_motion_lis331dl](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_1d46a3

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Tri Axis Accel Breakout H3 LIS331 DL · 1d46a3](../../../oomp_project_github_sparkfun_triple_axis_accelerometer_breakout_h3_lis331_dl_spark_fun_tri_axis_accel_breakout_h3_lis331_dl_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d46a3&block=B2) | layout_001 | U1, C2, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 1d46a3 B2">](circuit.svg)

Diagram from 1d46a3 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 1d46a3 | U1 · VDDIO | Local bypass · C1 10uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d46a3&block=B2) |
| 1d46a3 | U1 · VDD | Local bypass · C2 0.1uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d46a3&block=B2) |

## Components

H3LIS331DL, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), 10uF

First listed board · [1d46a3 analysis](../../../../parts/oomp_project_github_sparkfun_triple_axis_accelerometer_breakout_h3_lis331_dl_spark_fun_tri_axis_accel_breakout_h3_lis331_dl_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_lis331dl_sparkfun_spar_1d46a3`
<!-- block-examples:end -->
