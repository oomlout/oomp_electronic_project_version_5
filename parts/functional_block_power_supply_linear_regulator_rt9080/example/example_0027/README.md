<!-- block-examples:start -->
# Linear regulator · RT9080-3.3 · Example 27

[functional_block_power_supply_linear_regulator_rt9080](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_bdaea9_b10

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SparkFun Thing Plus - ESP32-S3 · bdaea9](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_s3_spark_fun_thing_plus_esp32_s3_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdaea9&block=B10) | layout_001 | U6, C13, C10 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on bdaea9 B10">](circuit.svg)

Diagram from bdaea9 · B10. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| bdaea9 | U6 · VIN | Input bypass · C10 2.2uF · VIN to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdaea9&block=B10) |
| bdaea9 | U6 · VOUT | Output bypass · C13 1.0uF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdaea9&block=B10) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad)

First listed board · [bdaea9 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_s3_spark_fun_thing_plus_esp32_s3_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_rt9080_sparkfun_spar_bdaea9_b10`
<!-- block-examples:end -->
