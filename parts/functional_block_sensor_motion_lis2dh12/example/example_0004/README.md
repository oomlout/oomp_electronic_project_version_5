<!-- block-examples:start -->
# Motion sensor · LIS2DH12 · Example 4

[functional_block_sensor_motion_lis2dh12](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_e8310f

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun RTK Express · e8310f](../../../oomp_project_github_sparkfun_spark_fun_rtk_express_spark_fun_rtk_express_current/README.md#inside-the-board) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8310f&block=B12) | [layout_001](layout_001/README.md) | U13, C28, C19 | proposed |
| [Spark Fun RTK Express Plus · fd6c1b](../../../oomp_project_github_sparkfun_spark_fun_rtk_express_plus_spark_fun_rtk_express_plus_current/README.md#inside-the-board) | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd6c1b&block=B13) | [layout_002](layout_002/README.md) | U13, C28, C19 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e8310f B12">](circuit.svg)

Diagram from e8310f · B12. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e8310f | U13 · VDD | Local bypass · C19 10uF · 3.3V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8310f&block=B12) |
| e8310f | U13 · VDD | Local bypass · C28 0.1uF · 3.3V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8310f&block=B12) |
| fd6c1b | U13 · VDD | Local bypass · C19 10uF · 3.3V to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd6c1b&block=B13) |
| fd6c1b | U13 · VDD | Local bypass · C28 0.1uF · 3.3V to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd6c1b&block=B13) |

## Components

LIS2DH12, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad)

First listed board · [e8310f analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_rtk_express_spark_fun_rtk_express_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_lis2dh12_sparkfun_spar_e8310f`
<!-- block-examples:end -->
