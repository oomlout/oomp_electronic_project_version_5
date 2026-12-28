<!-- atlas-category:start -->
# USB data · ATmega328P Arduino Uno

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0289 · c82784

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_uno_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_atmega328p/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_uno_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.84 × 53.6 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | PRTR5V0U2X | 2 → /USB_D-, 3 → /USB_D+ | Signal names on the same device | [B27](../../../functional_block_protection_transient_suppression/example/example_0011/README.md) |
| J1 | USB_C_Receptacle_USB2.0 | A6 → /USB_D+, A7 → /USB_D-, B6 → /USB_D+, B7 → /USB_D- | Signal names on the same connector | [B1](../../../functional_block_connector_usb/example/example_0180/README.md) |
| U1 | CH340C | 5 → /USB_D+, 6 → /USB_D- | Signal names on the same device | [B17](../../../functional_block_communication_usb_uart_ch340/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on ATmega328P Arduino Uno](summary.svg)](summary.svg)
<!-- atlas-category:end -->
