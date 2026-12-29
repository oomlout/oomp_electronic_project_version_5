<!-- atlas-category:start -->
# UART · Spark Fun Cypress USBUART BOB

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0398 · c0bf4b

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_usb_uart_serial_breakout_cy7_c65213_spark_fun_cypress_usbuart_bob_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_uart/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_usb_uart_serial_breakout_cy7_c65213_spark_fun_cypress_usbuart_bob_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 43.18 × 20.32 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | FTDI_BASICPTH | RXI → RXD, TXO → TXD | Signal names on the same connector | [B16](../../../functional_block_connector_uart/example/example_0035/README.md) |
| J4 | M12PTH | 7 → RXD, 8 → TXD | Signal names on the same connector | [B14](../../../functional_block_connector_header/example/example_2613/README.md) |
| U1 | CY7C65213 | 1 → TXD, 5 → RXD | Signal names on the same device | [B10](../../../functional_block_communication_usb_uart_cy7c65213/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun Cypress USBUART BOB](summary.svg)](summary.svg)
<!-- atlas-category:end -->
