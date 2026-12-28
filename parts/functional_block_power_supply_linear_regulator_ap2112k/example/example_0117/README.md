<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 117

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_92a57e

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Micro Mod Environmental · 92a57e](../../../oomp_project_github_sparkfun_micro_mod_environmental_sensor_function_board_micro_mod_environmental_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92a57e&block=B3) | [layout_001](layout_001/README.md) | U4, C5, C6 | proposed |
| [ESP32 Function · 49ad4d](../../../oomp_project_github_sparkfun_spark_fun_wi_fi_function_board_esp32_esp32_function_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B7) | [layout_002](layout_002/README.md) | U3, C4, C6 | proposed |
| [Spark Fun GNSS NEO M9 N · f8875f](../../../oomp_project_github_sparkfun_spark_fun_gnss_function_board_neo_m9_n_spark_fun_gnss_neo_m9_n_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8875f&block=B6) | [layout_003](layout_003/README.md) | U2, C4, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 92a57e B3">](circuit.svg)

Diagram from 92a57e · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 92a57e | U4 · IN | Input bypass · C6 1.0uF · VCC to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92a57e&block=B3) |
| 92a57e | U4 · OUT | Output bypass · C5 1.0uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92a57e&block=B3) |
| 49ad4d | U3 · IN | Input bypass · C6 1.0uF · VCC to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B7) |
| 49ad4d | U3 · OUT | Output bypass · C4 1.0uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B7) |
| f8875f | U2 · IN | Input bypass · C6 1.0uF · VCC to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8875f&block=B6) |
| f8875f | U2 · OUT | Output bypass · C4 1.0uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8875f&block=B6) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [92a57e analysis](../../../../parts/oomp_project_github_sparkfun_micro_mod_environmental_sensor_function_board_micro_mod_environmental_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_92a57e`
<!-- block-examples:end -->
