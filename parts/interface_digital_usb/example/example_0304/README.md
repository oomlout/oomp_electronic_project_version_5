<!-- atlas-category:start -->
# USB data · STM32F103 Bluepill

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0304 · d245e1

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_hanqaqa_easyduino_stm32f103_bluepill_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_stm32/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_hanqaqa_easyduino_stm32f103_bluepill_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 23 × 53 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB_C_Receptacle_USB2.0 | A6 → /USB_D+, A7 → /USB_D-, B6 → /USB_D+, B7 → /USB_D- | Signal names on the same connector | [B1](../../../functional_block_connector_usb/example/example_0181/README.md) |
| J2 | Conn_01x20 | 8 → /USB_D-, 9 → /USB_D+ | Signal names on the same connector | [B12](../../../functional_block_connector_header/example/example_1292/README.md) |
| U2 | STM32F103C8Tx | 32 → /USB_D-, 33 → /USB_D+ | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_stm32f103c8tx/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on STM32F103 Bluepill](summary.svg)](summary.svg)
<!-- atlas-category:end -->
