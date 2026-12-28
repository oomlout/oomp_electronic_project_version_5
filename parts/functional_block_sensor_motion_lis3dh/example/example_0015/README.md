<!-- block-examples:start -->
# Motion sensor · LIS3DH · Example 15

[functional_block_sensor_motion_lis3dh](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_da8f7d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun LIS3 DH Breakout · da8f7d](../../../oomp_project_github_sparkfun_lis3_dh_breakout_spark_fun_lis3_dh_breakout_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=da8f7d&block=B2) | layout_001 | U1, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on da8f7d B2">](circuit.svg)

Diagram from da8f7d · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| da8f7d | U1 · VDDIO | Local bypass · C1 0.1uF · VCC to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=da8f7d&block=B2) |
| da8f7d | U1 · VDDIO | Local bypass · C2 10uF · VCC to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=da8f7d&block=B2) |

## Components

[electronic_sensor_accelerometer_lga_16_st_lis3dhtr](https://oom.lt/electronic_sensor_accelerometer_lga_16_st_lis3dhtr), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad)

First listed board · [da8f7d analysis](../../../../parts/oomp_project_github_sparkfun_lis3_dh_breakout_spark_fun_lis3_dh_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_lis3dh_sparkfun_spar_da8f7d`
<!-- block-examples:end -->
