<!-- atlas-category:start -->
# UART · Micro Mod SAMD51

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0422 · c9570e

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_processor_board_samd51_micro_mod_samd51_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_micromod/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_processor_board_samd51_micro_mod_samd51_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | MICROMOD-2222 | 17 → TXO, 19 → RXI, 20 → SDA1/RX2, 22 → SCL1/TX2, 51 → SDA1/RX2, 53 → SCL1/TX2 | Signal names on the same connector | [B11](../../../functional_block_connector_card_edge/example/example_0006/README.md) |
| U2 | ATSAMD51J20A-A | 29 → SCL1/TX2, 30 → SDA1/RX2, 59 → RXI, 60 → TXO | Signal names on the same device | [B2](../../../functional_block_controller_microcontroller_atsamd51j20aa/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Micro Mod SAMD51](summary.svg)](summary.svg)
<!-- atlas-category:end -->
