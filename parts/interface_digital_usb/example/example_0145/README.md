<!-- atlas-category:start -->
# USB data · ESP32

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0145 · 63cfd7

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_esp32_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0013/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_esp32_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 28.4 × 47.92 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | SP0503BAHT | 2 → /USB_D+, 3 → /USB_D- | Signal names on the same device | [B6](../../../functional_block_analog_diode/example/example_0317/README.md) |
| J1 | USB_C_Receptacle_USB2.0 | A6 → /USB_D+, A7 → /USB_D-, B6 → /USB_D+, B7 → /USB_D- | Signal names on the same connector | [B13](../../../functional_block_connector_usb/example/example_0177/README.md) |
| U1 | CP2102N-Axx-xQFN28 | 4 → /USB_D+, 5 → /USB_D- | Signal names on the same device | [B11](../../../functional_block_communication_usb_uart_cp2102/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on ESP32](summary.svg)](summary.svg)
<!-- atlas-category:end -->
