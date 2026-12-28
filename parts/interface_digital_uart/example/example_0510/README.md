<!-- atlas-category:start -->
# UART · Red Five

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0510 · f86e88

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_red_v_red_five_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_v_red_five_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP11 | JP11 | 1 → RXI, 2 → TXO, 1@2 → RXI, 2@2 → TXO | Signal names on the same connector | [B31](../../../functional_block_connector_header/example/example_2968/README.md) |
| U4 | FE310 | 38 → RXI, 39 → TXO | Signal names on the same device | [B11](../../../functional_block_controller_microcontroller_fe310/example/example_0002/README.md) |
| U6 | MK22FN128VLH10 | 39 → TXO, 40 → RXI | Signal names on the same device | [B2](../../../functional_block_programming_debug_controller/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Red Five](summary.svg)](summary.svg)
<!-- atlas-category:end -->
