<!-- block-examples:start -->
# Linear regulator · RT9080-3.3 · Example 22

[functional_block_power_supply_linear_regulator_rt9080](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_933e6f_b12

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SparkFun IoT RedBoard - RP2350 · 933e6f](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_rp2350_spark_fun_io_t_red_board_rp2350_current/README.md#inside-the-board) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=933e6f&block=B12) | layout_001 | U11, C27, C29, C32 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 933e6f B12">](circuit.svg)

Diagram from 933e6f · B12. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 933e6f | U11 · VIN | Input bypass · C27 0.1uF · VBUS to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=933e6f&block=B12) |
| 933e6f | U11 · VIN | Input bypass · C29 2.2uF · VBUS to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=933e6f&block=B12) |
| 933e6f | U11 · VOUT | Output bypass · C32 2.2uF · 3.3V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=933e6f&block=B12) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad)

First listed board · [933e6f analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_io_t_red_board_rp2350_spark_fun_io_t_red_board_rp2350_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_rt9080_sparkfun_spar_933e6f_b12`
<!-- block-examples:end -->
