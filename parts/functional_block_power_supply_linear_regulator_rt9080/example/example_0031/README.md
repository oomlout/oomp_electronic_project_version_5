<!-- block-examples:start -->
# Linear regulator · RT9080-3.3 · Example 31

[functional_block_power_supply_linear_regulator_rt9080](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_ce13b9

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SparkFun Allband GNSS RTK Breakout - mosaic-G5 P3 · ce13b9](../../../oomp_project_github_sparkfun_spark_fun_gnss_mosaic_g5_p3_spark_fun_gnss_mosaic_g5_p3_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce13b9&block=B7) | layout_001 | U2, C1, C14 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on ce13b9 B7">](circuit.svg)

Diagram from ce13b9 · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| ce13b9 | U2 · VIN | Input bypass · C1 0.1uF · 5V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce13b9&block=B7) |
| ce13b9 | U2 · VOUT | Output bypass · C14 1.0uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce13b9&block=B7) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [ce13b9 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_gnss_mosaic_g5_p3_spark_fun_gnss_mosaic_g5_p3_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_rt9080_sparkfun_spar_ce13b9`
<!-- block-examples:end -->
