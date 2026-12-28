<!-- atlas-category:start -->
# UART · Micro Mod RP2040 Processor Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0244 · 73492a

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_processor_rp2040_micro_mod_rp2040_processor_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_micromod/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_processor_rp2040_micro_mod_rp2040_processor_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | MICROMOD-2222 | 16 → I2C_~{INT}/TX2, 17 → TX1, 19 → RX1, 20 → SPI_~{CS1}/SDIO_DAT3/RX2, 22 → I2C_~{INT}/TX2, 70 → SPI_~{CS1}/SDIO_DAT3/RX2 | Signal names on the same connector | [B15](../../../functional_block_connector_card_edge/example/example_0003/README.md) |
| U3 | RP2040 | 2 → TX1, 3 → RX1, 11 → I2C_~{INT}/TX2, 12 → SPI_~{CS1}/SDIO_DAT3/RX2 | Signal names on the same device | [B2](../../../functional_block_controller_microcontroller_rp2040/example/example_0022/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Micro Mod RP2040 Processor Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
