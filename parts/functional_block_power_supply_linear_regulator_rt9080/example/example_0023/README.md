<!-- block-examples:start -->
# Linear regulator · RT9080-3.3 · Example 23

[functional_block_power_supply_linear_regulator_rt9080](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_b49130

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SparkFun OpenScale - IoT · b49130](../../../oomp_project_github_sparkfun_spark_fun_open_scale_io_t_spark_fun_open_scale_bt_current/README.md#inside-the-board) | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b49130&block=B11) | layout_001 | U4, C17, C6, C8, C18, C7 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b49130 B11">](circuit.svg)

Diagram from b49130 · B11. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b49130 | U4 · VIN | Input bypass · C17 0.1uF · 5V to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b49130&block=B11) |
| b49130 | U4 · VIN | Input bypass · C18 10uF · 5V to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b49130&block=B11) |
| b49130 | U4 · VIN | Input bypass · C6 0.1uF · 5V to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b49130&block=B11) |
| b49130 | U4 · VOUT | Output bypass · C7 10uF · 3.3V to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b49130&block=B11) |
| b49130 | U4 · VOUT | Output bypass · C8 0.1uF · 3.3V to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b49130&block=B11) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad)

First listed board · [b49130 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_open_scale_io_t_spark_fun_open_scale_bt_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_rt9080_sparkfun_spar_b49130`
<!-- block-examples:end -->
