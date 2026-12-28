<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 94

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_47fe07

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun ZED F9 R · 47fe07](../../../oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_zed_f9_r_spark_fun_zed_f9_r_current/README.md#inside-the-board) | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47fe07&block=B13) | layout_001 | U5, C12, C5, C10, C2, C9 | proposed |
| [Spark Fun ZED F9 R u FL · 2b6580](../../../oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_zed_f9_r_spark_fun_zed_f9_r_u_fl_current/README.md#inside-the-board) | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b6580&block=B13) | layout_001 | U5, C12, C5, C10, C2, C9 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 47fe07 B13">](circuit.svg)

Diagram from 47fe07 · B13. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 47fe07 | U5 · IN | Input bypass · C9 1.0uF · VIN to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47fe07&block=B13) |
| 47fe07 | U5 · OUT | Output bypass · C10 1.0uF · 3.3V to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47fe07&block=B13) |
| 47fe07 | U5 · OUT | Output bypass · C12 0.1uF · 3.3V to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47fe07&block=B13) |
| 47fe07 | U5 · OUT | Output bypass · C2 1.0uF · 3.3V to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47fe07&block=B13) |
| 47fe07 | U5 · OUT | Output bypass · C5 0.1uF · 3.3V to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47fe07&block=B13) |
| 2b6580 | U5 · IN | Input bypass · C9 1.0uF · VIN to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b6580&block=B13) |
| 2b6580 | U5 · OUT | Output bypass · C10 1.0uF · 3.3V to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b6580&block=B13) |
| 2b6580 | U5 · OUT | Output bypass · C12 0.1uF · 3.3V to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b6580&block=B13) |
| 2b6580 | U5 · OUT | Output bypass · C2 1.0uF · 3.3V to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b6580&block=B13) |
| 2b6580 | U5 · OUT | Output bypass · C5 0.1uF · 3.3V to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b6580&block=B13) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [47fe07 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_zed_f9_r_spark_fun_zed_f9_r_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_47fe07`
<!-- block-examples:end -->
