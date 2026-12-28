<!-- atlas-category:start -->
# USB data · Adafruit Metro RP2350

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0001 · 001761

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_rp2350_pcb_adafruit_metro_rp2350_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_rp2350_pcb_adafruit_metro_rp2350_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | HEADER-1X4ROUND | 2 → USBH_D-, 3 → USBH_D+ | Signal names on the same connector | [B40](../../../functional_block_connector_header/example/example_0001/README.md) |
| X3 | USB Type C | A6 → USB_D+, A7 → USB_D-, B6 → USB_D+, B7 → USB_D- | Signal names on the same connector | [B41](../../../functional_block_connector_usb/example/example_0001/README.md) |
| X4 | RP2350B | 40 → USBH_D+, 42 → USBH_D-, 66 → D-, 67 → D+ | Signal names on the same connector | [B6](../../../functional_block_controller_microcontroller_rp2350/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Adafruit Metro RP2350](summary.svg)](summary.svg)
<!-- atlas-category:end -->
