<!-- atlas-category:start -->
# UART · stm32_board

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0537 · 7ba59d

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_devnithw_stm32_devboard_stm32_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_stm32/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_devnithw_stm32_devboard_stm32_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 37 × 32.8 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | Conn_01x04_Pin | 2 → /USART1_TX, 3 → /USART1_RX | Signal names on the same connector | [B7](../../../functional_block_connector_uart/example/example_0044/README.md) |
| U2 | STM32F103C8Tx | 42 → /USART1_TX, 43 → /USART1_RX | Signal names on the same device | [B1](../../../functional_block_controller_microcontroller_stm32/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on stm32_board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
