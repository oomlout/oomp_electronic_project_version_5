<!-- atlas-category:start -->
# UART · Micro Mod Processor STM32 WB5 MMG

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0048 · 169557

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_processor_stm32_wb5_mmg_micro_mod_processor_stm32_wb5_mmg_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_micromod/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_processor_stm32_wb5_mmg_micro_mod_processor_stm32_wb5_mmg_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | MICROMOD-2222 | 17 → TX1/DEV_RX1, 19 → RX1/DEV_TX1, 20 → LP_RX2/DEV_TX2, 22 → LP_TX2/DEV_RX2 | Signal names on the same connector | [B5](../../../functional_block_connector_micromod/example/example_0002/README.md) |
| U1 | STM32WB5MMG | 9 → LP_TX2/DEV_RX2, 12 → LP_RX2/DEV_TX2, 28 → RX1/DEV_TX1, 51 → TX1/DEV_RX1 | Signal names on the same device | [B3](../../../functional_block_controller_microcontroller_stm32wb5mmg/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Micro Mod Processor STM32 WB5 MMG](summary.svg)](summary.svg)
<!-- atlas-category:end -->
