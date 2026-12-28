<!-- block-examples:start -->
# Linear regulator · RT9080-3.3 · Example 20

[functional_block_power_supply_linear_regulator_rt9080](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_7b8ce7

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SparkFun Allband GNSS RTK Breakout - ZED-X20P (Qwiic) · 7b8ce7](../../../oomp_project_github_sparkfun_spark_fun_gnss_zed_x20_p_spark_fun_gnss_zed_x20_p_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b8ce7&block=B9) | layout_001 | U2, C1, C5, C2, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 7b8ce7 B9">](circuit.svg)

Diagram from 7b8ce7 · B9. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 7b8ce7 | U2 · VIN | Input bypass · C1 0.1uF · 5V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b8ce7&block=B9) |
| 7b8ce7 | U2 · VOUT | Output bypass · C2 10uF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b8ce7&block=B9) |
| 7b8ce7 | U2 · VOUT | Output bypass · C5 0.1uF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b8ce7&block=B9) |
| 7b8ce7 | U2 · VOUT | Output bypass · C8 33pF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b8ce7&block=B9) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad), [electronic_capacitor_0603_33_pico_farad](https://oom.lt/electronic_capacitor_0603_33_pico_farad)

First listed board · [7b8ce7 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_gnss_zed_x20_p_spark_fun_gnss_zed_x20_p_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_rt9080_sparkfun_spar_7b8ce7`
<!-- block-examples:end -->
