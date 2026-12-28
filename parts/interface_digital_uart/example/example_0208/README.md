<!-- atlas-category:start -->
# UART · SparkFun IoT RedBoard - ESP32-P4 (PoE)

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0208 · 61f093

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_po_e_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_p4_spark_fun_io_t_red_board_esp32_p4_po_e_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| H1 | RedBoard | D0 → IO38/UART0_RX, D1 → IO37/UART0_TX | Signal names on the same connector | [B78](../../../functional_block_connector_header_redboard/example/example_0001/README.md) |
| J9 | Conn_01x08 | 1 → IO38/UART0_RX, 2 → IO37/UART0_TX | Signal names on the same connector | [B77](../../../functional_block_connector_header/example/example_1357/README.md) |
| U1 | ESP32-P4 | 58 → IO29/MAC_RXD0, 60 → IO30/MAC_RXD1, 65 → IO34/MAC_TXD0, 66 → IOB35/MAC_TXD1, 69 → IO37/UART0_TX, 70 → IO38/UART0_RX | Signal names on the same device | [B10](../../../functional_block_controller_microcontroller_esp32_p4/example/example_0002/README.md) |
| U6 | DP83825 | 17 → IO30/MAC_RXD1, 18 → IO29/MAC_RXD0, 23 → IO34/MAC_TXD0, 24 → IOB35/MAC_TXD1 | Signal names on the same device | [B64](../../../functional_block_communication_ethernet/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on SparkFun IoT RedBoard - ESP32-P4 (PoE)](summary.svg)](summary.svg)
<!-- atlas-category:end -->
