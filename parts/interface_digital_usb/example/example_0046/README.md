<!-- atlas-category:start -->
# USB data · Adafruit Fruit Jam

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0046 · 1eab69

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/README.md) · [Board pattern](../../../board_pattern_controller_computer/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 85.725 × 53.975 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X2ROUND | 1 → USBH_D+, 2 → USBH_D- | Signal names on the same connector | [B58](../../../functional_block_connector_header/example/example_0163/README.md) |
| JP3 | 2x16 SOCKET | 14 → D-3, 16 → D+3 | Signal names on the same connector | [B59](../../../functional_block_connector_header_expansion/example/example_0001/README.md) |
| X2 | USB_TYPEA | D+ → D+1, D- → D-1 | Signal names on the same connector | [B63](../../../functional_block_connector_usb/example/example_0020/README.md) |
| X3 | USB Type C | A6 → USB_D+, A7 → USB_D-, B6 → USB_D+, B7 → USB_D- | Signal names on the same connector | [B1](../../../functional_block_connector_usb/example/example_0019/README.md) |
| X4 | RP2350B | 66 → D-, 67 → D+, 78 → USBH_D+, 79 → USBH_D- | Signal names on the same connector | [B11](../../../functional_block_controller_microcontroller_rp2350/example/example_0002/README.md) |
| X5 | USB_TYPEA | D+ → D+2, D- → D-2 | Signal names on the same connector | [B64](../../../functional_block_connector_usb/example/example_0021/README.md) |
| X6 | CH334F | 7 → D-3, 8 → D+3, 9 → D-2, 10 → D+2, 11 → D-1, 12 → D+1, 14 → USBH_D-, 15 → USBH_D+ | Signal names on the same connector | [B49](../../../functional_block_communication_usb_hub/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Adafruit Fruit Jam](summary.svg)](summary.svg)
<!-- atlas-category:end -->
