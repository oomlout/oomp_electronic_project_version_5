<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 129

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_b4395f_b9

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Data Logger Io T 9 DOF · b4395f](../../../oomp_project_github_sparkfun_spark_fun_data_logger_io_t_9_do_f_spark_fun_data_logger_io_t_9_dof_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b4395f&block=B9) | layout_001 | U6, C15, C17, C14, C16 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b4395f B9">](circuit.svg)

Diagram from b4395f · B9. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b4395f | U6 · IN | Input bypass · C16 2.2uF · VIN to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b4395f&block=B9) |
| b4395f | U6 · IN | Input bypass · C17 0.1uF · VIN to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b4395f&block=B9) |
| b4395f | U6 · OUT | Output bypass · C14 2.2uF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b4395f&block=B9) |
| b4395f | U6 · OUT | Output bypass · C15 0.1uF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b4395f&block=B9) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad)

First listed board · [b4395f analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_data_logger_io_t_9_do_f_spark_fun_data_logger_io_t_9_dof_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_b4395f_b9`
<!-- block-examples:end -->
