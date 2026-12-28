<!-- atlas-category:start -->
# USB data · Adafruit Newxie Nine Controller Board - No Displays Included

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0300 · cef1e7

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_newxie_nine_controller_board_pcb_adafruit_newxie_nine_controller_board_rev_a_current/README.md) · [Board pattern](../../../board_pattern_display_spi/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_newxie_nine_controller_board_pcb_adafruit_newxie_nine_controller_board_rev_a_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 228.6 × 31.75 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| ESD0 | USBLC6-2SC6 | 1 → USB_DM, 3 → USB_DP, 4 → USB_DP, 6 → USB_DM | Signal names on the same device | [B52](../../../functional_block_protection_transient_suppression/example/example_0006/README.md) |
| U1 | ESP32-S3-MINI-1-N4R2 | 23 → USB_DM, 24 → USB_DP | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_esp32/example/example_0029/README.md) |
| USB0 | USB-C | A6 → USB_DP, A7 → USB_DM, B6 → USB_DP, B7 → USB_DM | Signal names on the same connector | [B42](../../../functional_block_connector_usb/example/example_0151/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Adafruit Newxie Nine Controller Board - No Displays Included](summary.svg)](summary.svg)
<!-- atlas-category:end -->
