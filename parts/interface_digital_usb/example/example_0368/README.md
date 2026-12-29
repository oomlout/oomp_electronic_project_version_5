<!-- atlas-category:start -->
# USB data · stm32_board

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0368 · 7ba59d

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_devnithw_stm32_devboard_stm32_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_stm32/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_devnithw_stm32_devboard_stm32_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 37 × 32.8 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB_B_Micro | 2 → /USB_D-, 3 → /USB_D+ | Signal names on the same connector | [B2](../../../functional_block_connector_usb_micro_b/example/example_0002/README.md) |
| U2 | STM32F103C8Tx | 32 → /USB_D-, 33 → /USB_D+ | Signal names on the same device | [B1](../../../functional_block_controller_microcontroller_stm32/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on stm32_board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
