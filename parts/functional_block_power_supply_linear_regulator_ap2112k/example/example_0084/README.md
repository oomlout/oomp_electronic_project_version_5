<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 84

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_1fc599

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Data Logger Io T · 1fc599](../../../oomp_project_github_sparkfun_spark_fun_data_logger_io_t_spark_fun_data_logger_io_t_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1fc599&block=B8) | layout_001 | U3, C10, C14, C13, C9 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 1fc599 B8">](circuit.svg)

Diagram from 1fc599 · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 1fc599 | U3 · IN | Input bypass · C10 0.1uF · VIN to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1fc599&block=B8) |
| 1fc599 | U3 · IN | Input bypass · C9 2.2uF · VIN to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1fc599&block=B8) |
| 1fc599 | U3 · OUT | Output bypass · C13 2.2uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1fc599&block=B8) |
| 1fc599 | U3 · OUT | Output bypass · C14 0.1uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1fc599&block=B8) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad)

First listed board · [1fc599 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_data_logger_io_t_spark_fun_data_logger_io_t_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_1fc599`
<!-- block-examples:end -->
