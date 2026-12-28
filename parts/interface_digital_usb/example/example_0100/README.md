<!-- atlas-category:start -->
# USB data · GNSS Flex Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0100 · 440156

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_flex_breakout_gnss_flex_breakout_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_flex_breakout_gnss_flex_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 63.5 × 50.8 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D17 | DT1042-04SO | 1 → USB2_D-, 3 → USB2_D+, 4 → USB2_D+, 6 → USB2_D- | Signal names on the same device | [B66](../../../functional_block_protection_esd/example/example_0013/README.md) |
| J11 | Conn_02x10 | 15 → USB1_D-, 17 → USB1_D+ | Signal names on the same connector | [B38](../../../functional_block_connector_header_gnss/example/example_0001/README.md) |
| J7 | USB_C_Receptacle | A6 → USB2_D+, A7 → USB2_D-, B6 → USB2_D+, B7 → USB2_D- | Signal names on the same connector | [B1](../../../functional_block_connector_usb/example/example_0239/README.md) |
| TR2 | RFCMF1220100M4T | 2 → USB1_D-, 4 → USB1_D+ | Signal names on the same device | [B27](../../../functional_block_communication_usb_filter/example/example_0015/README.md) |
| U2 | CH342F | 3 → USB2_D+, 4 → USB2_D- | Signal names on the same device | [B28](../../../functional_block_communication_usb_uart_ch342/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on GNSS Flex Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
