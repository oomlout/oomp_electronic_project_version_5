<!-- atlas-category:start -->
# USB data · Micro Mod RP2040 Processor Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0167 · 73492a

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_processor_rp2040_micro_mod_rp2040_processor_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_micromod/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_processor_rp2040_micro_mod_rp2040_processor_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | MICROMOD-2222 | 3 → USB_D+, 5 → USB_D-, 35 → USBHOST_D+, 37 → USBHOST_D- | Signal names on the same connector | [B15](../../../functional_block_connector_card_edge/example/example_0003/README.md) |
| U2 | FSUSB30MUX_MSOP10 | 2 → USBHOST_D+, 3 → USB_D+, 4 → RP_D+, 6 → RP_D-, 7 → USB_D-, 8 → USBHOST_D- | Signal names on the same device | [B16](../../../functional_block_interface_usb_switch/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Micro Mod RP2040 Processor Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
