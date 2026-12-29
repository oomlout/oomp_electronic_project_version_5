<!-- atlas-category:start -->
# UART · Spark Fun USB RS485 Converter

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0256 · 7b2ba0

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_usb_rs_485_converter_spark_fun_usb_rs485_converter_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_bridge/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_usb_rs_485_converter_spark_fun_usb_rs485_converter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 39.37 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP5 | M04PTH | 2 → TX-O, 3 → RX-I | Signal names on the same connector | [B9](../../../functional_block_connector_header/example/example_2162/README.md) |
| U1 | FT232R | 1 → TX-O, 5 → RX-I | Signal names on the same device | [B6](../../../functional_block_communication_usb_uart_ft232/example/example_0014/README.md) |
| U2 | RS485 | 1 → RX-I, 4 → TX-O | Signal names on the same device | [B5](../../../functional_block_communication_rs485_transceiver/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun USB RS485 Converter](summary.svg)](summary.svg)
<!-- atlas-category:end -->
