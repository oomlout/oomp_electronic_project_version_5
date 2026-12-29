<!-- atlas-category:start -->
# USB data · Spark Fun Digi XBee Explorer USB C

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0129 · 565d7b

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_explorer_usb_c_spark_fun_digi_xbee_explorer_usb_c_current/README.md) · [Board pattern](../../../board_pattern_adapter_carrier/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_explorer_usb_c_spark_fun_digi_xbee_explorer_usb_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 35.56 × 59.69 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | USB Female Type C Connector | A6 → D+, A7 → D-, B6 → D+, B7 → D- | Signal names on the same connector | [B1](../../../functional_block_connector_usb/example/example_0255/README.md) |
| U5 | ESD Diode | 4 → D-, 6 → D+ | Signal names on the same device | [B32](../../../functional_block_protection_transient_suppression/example/example_0049/README.md) |
| U7 | FT231XS | 11 → D+, 12 → D- | Signal names on the same device | [B10](../../../functional_block_communication_usb_uart_ft231/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Spark Fun Digi XBee Explorer USB C](summary.svg)](summary.svg)
<!-- atlas-category:end -->
