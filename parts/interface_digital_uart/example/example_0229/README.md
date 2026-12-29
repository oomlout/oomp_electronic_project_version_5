<!-- atlas-category:start -->
# UART · Red Bot

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0229 · 6b5ee6

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_red_bot_with_optical_encoder_red_bot_current/README.md) · [Board pattern](../../../board_pattern_controller_robotics/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_bot_with_optical_encoder_red_bot_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 93.98 × 49.53 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP10 | M03X2SMT | 1 → SENSOR_0/SW_TXO, 2 → SENSOR_1/SW_RXI | Signal names on the same connector | [B30](../../../functional_block_connector_header_io/example/example_0016/README.md) |
| MOD1 | XBEE-1B3 | 2 → XBEE_TXO, 3 → XBEE_RXI | Signal names on the same connector | [B39](../../../functional_block_connector_header_xbee/example/example_0004/README.md) |
| S3 | DPDT | 1 → TXO, 3 → SENSOR_0/SW_TXO, 4 → RXI, 5 → XBEE_TXO, 6 → SENSOR_1/SW_RXI | Signal names on the same device | [B43](../../../functional_block_input_switch/example/example_0549/README.md) |
| U1 | ATMEGA328P | 23 → SENSOR_0/SW_TXO, 24 → SENSOR_1/SW_RXI, 30 → RXI, 31 → TXO | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0027/README.md) |
| U5 | FT232RLSSOP | 1 → FT232_TXO, 5 → FT232_RXI | Signal names on the same device | [B23](../../../functional_block_communication_usb_uart_ft232/example/example_0012/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Red Bot](summary.svg)](summary.svg)
<!-- atlas-category:end -->
