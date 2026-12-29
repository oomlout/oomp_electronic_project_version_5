<!-- atlas-category:start -->
# USB data · Spark Fun Digi XBee Development Board

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0212 · 938029

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_development_board_spark_fun_digi_xbee_development_board_current/README.md) · [Board pattern](../../../board_pattern_adapter_carrier/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_development_board_spark_fun_digi_xbee_development_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 45.72 × 63.5 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| DIRECT_USB0 | USB Female Type C Connector | A6 → DIRECT_D+, A7 → DIRECT_D-, B6 → DIRECT_D+, B7 → DIRECT_D- | Signal names on the same connector | [B1](../../../functional_block_connector_usb/example/example_0300/README.md) |
| J2 | XBEE_UPDATEXBEE_SMD | 7 → XBEE_D+/SDA, 8 → XBEE_D- | Signal names on the same connector | [B35](../../../functional_block_connector_header_xbee/example/example_0005/README.md) |
| U3 | ESD Diode | 4 → DIRECT_D-, 6 → DIRECT_D+ | Signal names on the same device | [B50](../../../functional_block_protection_transient_suppression/example/example_0074/README.md) |
| U5 | ESD Diode | 4 → D-, 6 → D+ | Signal names on the same device | [B51](../../../functional_block_protection_transient_suppression/example/example_0075/README.md) |
| U6 | FSUSB42MUX | 3 → XBEE_D+/SDA, 4 → XBEE_D-, 8 → DIRECT_D-, 9 → DIRECT_D+ | Signal names on the same device | [B25](../../../functional_block_communication_usb_switch/example/example_0001/README.md) |
| U7 | FT231XS | 11 → D+, 12 → D- | Signal names on the same device | [B26](../../../functional_block_communication_usb_uart_ft231/example/example_0009/README.md) |
| UART0 | USB Female Type C Connector | A6 → D+, A7 → D-, B6 → D+, B7 → D- | Signal names on the same connector | [B3](../../../functional_block_connector_usb/example/example_0301/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Spark Fun Digi XBee Development Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
