<!-- block-examples:start -->
# Linear regulator · RT9080-3.3 · Example 33

[functional_block_power_supply_linear_regulator_rt9080](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_d81fcc

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SparkFun Quadband GNSS RTK with Heading Breakout - LG580P (Qwiic) · d81fcc](../../../oomp_project_github_sparkfun_spark_fun_gnss_lg580_p_spark_fun_gnss_lg580_p_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d81fcc&block=B9) | layout_001 | U2, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on d81fcc B9">](circuit.svg)

Diagram from d81fcc · B9. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| d81fcc | U2 · VIN | Input bypass · C1 0.1uF · 5V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d81fcc&block=B9) |
| d81fcc | U2 · VOUT | Output bypass · C2 10uF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d81fcc&block=B9) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad)

First listed board · [d81fcc analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_gnss_lg580_p_spark_fun_gnss_lg580_p_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_rt9080_sparkfun_spar_d81fcc`
<!-- block-examples:end -->
