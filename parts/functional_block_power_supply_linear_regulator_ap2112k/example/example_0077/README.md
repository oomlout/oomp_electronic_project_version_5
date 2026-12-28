<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 77

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_12e84b

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun GPS NEO M9 N ANT · 12e84b](../../../oomp_project_github_sparkfun_spark_fun_u_blox_neo_m9_n_spark_fun_gps_neo_m9_n_ant_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12e84b&block=B6) | layout_001 | U2, C4, C6 | proposed |
| [Qwiic GPS RTK ublox NEO M8 P · 83f40f](../../../oomp_project_github_sparkfun_qwiic_gps_rtk_qwiic_gps_rtk_ublox_neo_m8_p_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=83f40f&block=B7) | layout_001 | U2, C4, C6 | proposed |
| [Spark Fun GPS NEO M9 N SMA · 217bd6](../../../oomp_project_github_sparkfun_spark_fun_u_blox_neo_m9_n_spark_fun_gps_neo_m9_n_sma_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=217bd6&block=B6) | layout_001 | U2, C4, C6 | proposed |
| [Spark Fun GPS NEO M9 N u FL · 32d6f5](../../../oomp_project_github_sparkfun_spark_fun_u_blox_neo_m9_n_spark_fun_gps_neo_m9_n_u_fl_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d6f5&block=B6) | layout_001 | U2, C4, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 12e84b B6">](circuit.svg)

Diagram from 12e84b · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 12e84b | U2 · IN | Input bypass · C6 1.0uF · 5V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12e84b&block=B6) |
| 12e84b | U2 · OUT | Output bypass · C4 1.0uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12e84b&block=B6) |
| 83f40f | U2 · IN | Input bypass · C6 1.0uF · 5V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=83f40f&block=B7) |
| 83f40f | U2 · OUT | Output bypass · C4 1.0uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=83f40f&block=B7) |
| 217bd6 | U2 · IN | Input bypass · C6 1.0uF · 5V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=217bd6&block=B6) |
| 217bd6 | U2 · OUT | Output bypass · C4 1.0uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=217bd6&block=B6) |
| 32d6f5 | U2 · IN | Input bypass · C6 1.0uF · 5V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d6f5&block=B6) |
| 32d6f5 | U2 · OUT | Output bypass · C4 1.0uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d6f5&block=B6) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [12e84b analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_u_blox_neo_m9_n_spark_fun_gps_neo_m9_n_ant_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_12e84b`
<!-- block-examples:end -->
