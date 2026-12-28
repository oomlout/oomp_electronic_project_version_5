<!-- block-examples:start -->
# Linear regulator · RT9080-3.3 · Example 11

[functional_block_power_supply_linear_regulator_rt9080](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_237f4c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Qwiic GNSS SAM-M8Q · 237f4c](../../../oomp_project_github_sparkfun_spark_fun_qwiic_gnss_sam_m8_q_qwiic_gnss_sam_m8q_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=237f4c&block=B6) | layout_001 | U6, C1, C10 | proposed |
| [Qwiic GNSS SAM-M8Q · caa9fc](../../../oomp_project_github_sparkfun_spark_fun_qwiic_gnss_sam_m8_q_qwiic_gnss_sam_m8q_v0_1/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caa9fc&block=B6) | layout_001 | U6, C1, C10 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 237f4c B6">](circuit.svg)

Diagram from 237f4c · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 237f4c | U6 · VIN | Input bypass · C1 1.0uF · VBUS to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=237f4c&block=B6) |
| 237f4c | U6 · VOUT | Output bypass · C10 10uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=237f4c&block=B6) |
| caa9fc | U6 · VIN | Input bypass · C1 1.0uF · VBUS to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caa9fc&block=B6) |
| caa9fc | U6 · VOUT | Output bypass · C10 10uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=caa9fc&block=B6) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad)

First listed board · [237f4c analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_gnss_sam_m8_q_qwiic_gnss_sam_m8q_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_rt9080_sparkfun_spar_237f4c`
<!-- block-examples:end -->
