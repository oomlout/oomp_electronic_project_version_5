<!-- atlas-category:start -->
# USB data · Spark Fun LTE GNSS Breakout SARA R510 M8 S

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0089 · 3c01c2

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_lte_gnss_breakout_sara_r510_m8_s_spark_fun_lte_gnss_breakout_sara_r510_m8_s_current/README.md) · [Board pattern](../../../board_pattern_radio_cellular/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_lte_gnss_breakout_sara_r510_m8_s_spark_fun_lte_gnss_breakout_sara_r510_m8_s_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 76.2 × 50.8 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB_C_4-LAYER_PADS | A6 → USB_D+, A7 → USB_D-, B6 → USB_D+, B7 → USB_D- | Signal names on the same connector | [B1](../../../functional_block_connector_usb/example/example_0231/README.md) |
| J2 | USB_C_4-LAYER_PADS | A6 → USB_2_D+, A7 → USB_2_D-, B6 → USB_2_D+, B7 → USB_2_D- | Signal names on the same connector | [B2](../../../functional_block_connector_usb/example/example_0232/README.md) |
| J3 | USB_C_4-LAYER_PADS | A6 → SARA_USB_D+, A7 → SARA_USB_D-, B6 → SARA_USB_D+, B7 → SARA_USB_D- | Signal names on the same connector | [B3](../../../functional_block_connector_usb/example/example_0233/README.md) |
| U1 | SARA-R510M8S | 28 → SARA_USB_D-, 29 → SARA_USB_D+ | Signal names on the same device | [B66](../../../functional_block_communication_cellular/example/example_0005/README.md) |
| U2 | CH340C | 5 → USB_D+, 6 → USB_D- | Signal names on the same device | [B67](../../../functional_block_communication_usb_uart_ch340/example/example_0014/README.md) |
| U4 | CH340E_MSOP10 | 1 → USB_2_D+, 2 → USB_2_D- | Signal names on the same device | [B68](../../../functional_block_communication_usb_uart_ch340/example/example_0015/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Spark Fun LTE GNSS Breakout SARA R510 M8 S](summary.svg)](summary.svg)
<!-- atlas-category:end -->
