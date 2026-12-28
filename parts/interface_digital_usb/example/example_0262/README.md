<!-- atlas-category:start -->
# USB data · ESP32S3

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0262 · b2b6b3

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_esp32s3_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_esp32s3_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.86 × 63.8973 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB_C_Receptacle_USB2.0 | A6 → /USB1_D+, A7 → /USB1_D-, B6 → /USB1_D+, B7 → /USB1_D- | Signal names on the same connector | [B1](../../../functional_block_connector_usb/example/example_0178/README.md) |
| J2 | USB_C_Receptacle_USB2.0 | A6 → /USB2_D+, A7 → /USB2_D-, B6 → /USB2_D+, B7 → /USB2_D- | Signal names on the same connector | [B2](../../../functional_block_connector_usb/example/example_0179/README.md) |
| U1 | ESP32-S3-WROOM-1 | 13 → /USB2_D-, 14 → /USB2_D+ | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_esp32/example/example_0035/README.md) |
| U2 | ESP32-S3-DevKitC | 25 → /USB2_D-, 26 → /USB2_D+ | Signal names on the same connector | [B21](../../../functional_block_connector_header_esp32/example/example_0001/README.md) |
| U3 | CP2102N-Axx-xQFN28 | 4 → /USB1_D+, 5 → /USB1_D- | Signal names on the same device | [B20](../../../functional_block_communication_usb_uart_cp2102/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on ESP32S3](summary.svg)](summary.svg)
<!-- atlas-category:end -->
