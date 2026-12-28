<!-- atlas-category:start -->
# USB data · Raspberry Pi Pico 2040

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0053 · 231741

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_raspberry_pi_pico_2040_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2040/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_raspberry_pi_pico_2040_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 21 × 51 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB_C_Receptacle_USB2.0 | A6 → /USB_DP, A7 → /USB_DN, B6 → /USB_DP, B7 → /USB_DN | Signal names on the same connector | [B1](../../../functional_block_connector_usb/example/example_0176/README.md) |
| U2 | RP2040 | 46 → /USB_R_DN, 47 → /USB_R_DP | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_rp2040/example/example_0020/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Raspberry Pi Pico 2040](summary.svg)](summary.svg)
<!-- atlas-category:end -->
