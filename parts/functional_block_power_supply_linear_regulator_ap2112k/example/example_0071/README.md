<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 71

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_087d07

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SparkFun IoT RedBoard - ESP32-P4 &amp; ESP32-C5 (WiFi/BLE) · 087d07](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/README.md#inside-the-board) | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=087d07&block=B14) | layout_001 | U2, C18, C47, C5 | proposed |
| [SparkFun IoT RedBoard - ESP32-P4 (PoE) · 61f093](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_po_e_current/README.md#inside-the-board) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61f093&block=B12) | layout_001 | U2, C18, C47, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 087d07 B14">](circuit.svg)

Diagram from 087d07 · B14. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 087d07 | U2 · VOUT | Output bypass · C18 0.1uF · 3.3V to GND | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=087d07&block=B14) |
| 087d07 | U2 · VOUT | Output bypass · C47 10uF · 3.3V to GND | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=087d07&block=B14) |
| 087d07 | U2 · VOUT | Output bypass · C5 2.2uF · 3.3V to GND | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=087d07&block=B14) |
| 61f093 | U2 · VOUT | Output bypass · C18 0.1uF · 3.3V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61f093&block=B12) |
| 61f093 | U2 · VOUT | Output bypass · C47 10uF · 3.3V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61f093&block=B12) |
| 61f093 | U2 · VOUT | Output bypass · C5 2.2uF · 3.3V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61f093&block=B12) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_10_micro_farad](https://oom.lt/electronic_capacitor_0402_10_micro_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad)

First listed board · [087d07 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_087d07`
<!-- block-examples:end -->
