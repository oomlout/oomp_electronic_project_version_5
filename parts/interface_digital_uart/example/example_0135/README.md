<!-- atlas-category:start -->
# UART · Spark Fun Io T Red Board ESP32

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0135 · 3ccaa4

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_spark_fun_io_t_red_board_esp32_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_spark_fun_io_t_red_board_esp32_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J7 | CONN_08NO_SILK_FEMALE_PTH | 1 → ESP32_RXD0, 2 → ESP32_TXD0 | Signal names on the same connector | [B68](../../../functional_block_connector_header/example/example_1689/README.md) |
| J8 | CONN_08SMD-COMBO-FEMALE | 1 → ESP32_RXD0, 2 → ESP32_TXD0 | Signal names on the same connector | [B71](../../../functional_block_connector_header/example/example_1692/README.md) |
| U1 | ESP-WROOM-3232D | 34 → ESP32_RXD0, 35 → ESP32_TXD0 | Signal names on the same device | [B11](../../../functional_block_controller_microcontroller_esp32/example/example_0044/README.md) |
| U2 | CH340C | 2 → ESP32_RXD0, 3 → ESP32_TXD0 | Signal names on the same device | [B53](../../../functional_block_communication_usb_uart_ch340/example/example_0016/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun Io T Red Board ESP32](summary.svg)](summary.svg)
<!-- atlas-category:end -->
