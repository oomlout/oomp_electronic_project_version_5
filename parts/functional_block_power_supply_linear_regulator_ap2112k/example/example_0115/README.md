<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 115

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_8f7450

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun GPS RTK Surveyor · 8f7450](../../../oomp_project_github_sparkfun_spark_fun_rtk_surveyor_spark_fun_gps_rtk_surveyor_current/README.md#inside-the-board) | [B16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f7450&block=B16) | layout_001 | U2, C2, C4, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 8f7450 B16">](circuit.svg)

Diagram from 8f7450 · B16. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 8f7450 | U2 · IN | Input bypass · C6 1.0uF · 5V to GND | [B16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f7450&block=B16) |
| 8f7450 | U2 · OUT | Output bypass · C2 1.0uF · 3.3V to GND | [B16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f7450&block=B16) |
| 8f7450 | U2 · OUT | Output bypass · C4 1.0uF · 3.3V to GND | [B16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f7450&block=B16) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [8f7450 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_rtk_surveyor_spark_fun_gps_rtk_surveyor_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_8f7450`
<!-- block-examples:end -->
