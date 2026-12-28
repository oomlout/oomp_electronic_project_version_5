<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 72

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_087d07_b15

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SparkFun IoT RedBoard - ESP32-P4 &amp; ESP32-C5 (WiFi/BLE) · 087d07](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/README.md#inside-the-board) | [B15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=087d07&block=B15) | layout_001 | U6, C56 | proposed |
| [SparkFun IoT RedBoard - ESP32-P4 (PoE) · 61f093](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_po_e_current/README.md#inside-the-board) | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61f093&block=B13) | layout_001 | U3, C56 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 087d07 B15">](circuit.svg)

Diagram from 087d07 · B15. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 087d07 | U6 · VOUT | Output bypass · C56 2.2uF · 3.3V_P to GND | [B15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=087d07&block=B15) |
| 61f093 | U3 · VOUT | Output bypass · C56 2.2uF · 3.3V_P to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61f093&block=B13) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad)

First listed board · [087d07 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_087d07_b15`
<!-- block-examples:end -->
