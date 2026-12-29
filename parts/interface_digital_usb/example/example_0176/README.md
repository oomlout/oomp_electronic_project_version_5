<!-- atlas-category:start -->
# USB data · Spark Fun USB RS485 Converter

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0176 · 7b2ba0

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_usb_rs_485_converter_spark_fun_usb_rs485_converter_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_bridge/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_usb_rs_485_converter_spark_fun_usb_rs485_converter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 39.37 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | FT232R | 15 → USB_D+, 16 → USB_D- | Signal names on the same device | [B6](../../../functional_block_communication_usb_uart_ft232/example/example_0014/README.md) |
| X2 | USBSMD | D+ → USB_D+, D- → USB_D- | Signal names on the same connector | [B13](../../../functional_block_connector_usb/example/example_0281/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Spark Fun USB RS485 Converter](summary.svg)](summary.svg)
<!-- atlas-category:end -->
