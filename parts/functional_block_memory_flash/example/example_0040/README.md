<!-- block-examples:start -->
# Flash · W25Q128JVPIM · Example 40

[functional_block_memory_flash](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_087d07

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SparkFun IoT RedBoard - ESP32-P4 &amp; ESP32-C5 (WiFi/BLE) · 087d07](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/README.md#inside-the-board) | [B77](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=087d07&block=B77) | layout_001 | U4 | proposed |
| [SparkFun IoT RedBoard - ESP32-P4 (PoE) · 61f093](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_po_e_current/README.md#inside-the-board) | [B82](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61f093&block=B82) | layout_001 | U4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 087d07 B77">](circuit.svg)

Diagram from 087d07 · B77. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 087d07 | U4 · VCC | Local bypass · C32 1.0uF · VDD_FLASH to GND (inferred, 2.61 mm) | [B94](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=087d07&block=B94) |
| 087d07 | U4 · VCC | Local bypass · C51 0.1uF · VDD_FLASH to GND (inferred, 1.63 mm) | [B90](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=087d07&block=B90) |
| 61f093 | U4 · VCC | Local bypass · C32 1.0uF · VDD_FLASH to GND (inferred, 2.61 mm) | [B100](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61f093&block=B100) |
| 61f093 | U4 · VCC | Local bypass · C51 0.1uF · VDD_FLASH to GND (inferred, 1.63 mm) | [B94](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=61f093&block=B94) |

## Components

W25Q128JVPIM

First listed board · [087d07 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_wi_fi_ble_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_memory_flash_sparkfun_spar_087d07`
<!-- block-examples:end -->
