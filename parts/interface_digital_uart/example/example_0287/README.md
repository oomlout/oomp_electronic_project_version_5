<!-- atlas-category:start -->
# UART · Pro Mini Candy

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0287 · 8682bf

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_pro_mini_candy_pro_mini_candy_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0016/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pro_mini_candy_pro_mini_candy_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 17.78 × 33.02 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | FTDI Basic | 2 → TXO, 3 → RXI | Signal names on the same connector | [B15](../../../functional_block_connector_uart/example/example_0026/README.md) |
| JP7 | M12PTH | 11 → RXI, 12 → TXO | Signal names on the same connector | [B14](../../../functional_block_connector_header/example/example_2228/README.md) |
| U1 | ATMEGA328 | 30 → RXI, 31 → TXO | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0031/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Pro Mini Candy](summary.svg)](summary.svg)
<!-- atlas-category:end -->
