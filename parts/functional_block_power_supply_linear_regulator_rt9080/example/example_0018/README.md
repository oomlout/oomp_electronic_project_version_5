<!-- block-examples:start -->
# Linear regulator · RT9080-3.3 · Example 18

[functional_block_power_supply_linear_regulator_rt9080](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_69d444_b9

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SparkFun Thing Plus - ESP32-C5 · 69d444](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c5_spark_fun_thing_plus_esp32_c5_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B9) | layout_001 | U4, C4, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 69d444 B9">](circuit.svg)

Diagram from 69d444 · B9. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 69d444 | U4 · VIN | Input bypass · C4 2.2uF · VIN to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B9) |
| 69d444 | U4 · VOUT | Output bypass · C5 2.2uF · 3.3V_P to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444&block=B9) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad)

First listed board · [69d444 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c5_spark_fun_thing_plus_esp32_c5_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_rt9080_sparkfun_spar_69d444_b9`
<!-- block-examples:end -->
