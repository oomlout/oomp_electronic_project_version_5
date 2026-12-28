<!-- atlas-category:start -->
# USB data · Pico Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0011 · 05fc76

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_pico_board_pico_board_current/README.md) · [Board pattern](../../../board_pattern_sensor_interface_usb/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pico_board_pico_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 110.499 × 59.055 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | FT232RLSSOP | 15 → USB_D+, 16 → USB_D- | Signal names on the same device | [B16](../../../functional_block_communication_usb_uart_ft232/example/example_0004/README.md) |
| X1 | USBSMD | D+ → USB_D+, D- → USB_D- | Signal names on the same connector | [B17](../../../functional_block_connector_usb/example/example_0186/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Pico Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
