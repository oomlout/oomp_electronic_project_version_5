<!-- atlas-category:start -->
# USB data · FT232 R Breakout

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0103 · 44e0a0

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_ft232_rl_usb_breakout_ft232_r_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_uart/example/example_0015/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ft232_rl_usb_breakout_ft232_r_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 30.48 × 20.32 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP7 | USB_MICROB_PLUGCONN-11752 | D+1 → USB_D+, D-1 → USB_D- | Signal names on the same connector | [B7](../../../functional_block_connector_usb/example/example_0243/README.md) |
| U1 | FT232R | 15 → USB_D+, 16 → USB_D- | Signal names on the same device | [B3](../../../functional_block_communication_usb_uart_ft232/example/example_0007/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on FT232 R Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
