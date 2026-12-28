<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 85

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_1fc599_b9

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Data Logger Io T · 1fc599](../../../oomp_project_github_sparkfun_spark_fun_data_logger_io_t_spark_fun_data_logger_io_t_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1fc599&block=B9) | layout_001 | U8, C2, C27, C1, C21, C22, C24, C26, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 1fc599 B9">](circuit.svg)

Diagram from 1fc599 · B9. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 1fc599 | U8 · IN | Input bypass · C21 2.2uF · VIN to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1fc599&block=B9) |
| 1fc599 | U8 · IN | Input bypass · C22 2.2uF · VIN to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1fc599&block=B9) |
| 1fc599 | U8 · IN | Input bypass · C24 2.2uF · VIN to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1fc599&block=B9) |
| 1fc599 | U8 · OUT | Output bypass · C1 2.2uF · 3.3V_SW to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1fc599&block=B9) |
| 1fc599 | U8 · OUT | Output bypass · C2 0.1uF · 3.3V_SW to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1fc599&block=B9) |
| 1fc599 | U8 · OUT | Output bypass · C26 2.2uF · 3.3V_SW to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1fc599&block=B9) |
| 1fc599 | U8 · OUT | Output bypass · C27 0.1uF · 3.3V_SW to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1fc599&block=B9) |
| 1fc599 | U8 · OUT | Output bypass · C8 2.2uF · 3.3V_SW to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1fc599&block=B9) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad)

First listed board · [1fc599 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_data_logger_io_t_spark_fun_data_logger_io_t_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_1fc599_b9`
<!-- block-examples:end -->
