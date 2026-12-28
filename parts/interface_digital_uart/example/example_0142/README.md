<!-- atlas-category:start -->
# UART · Sparkfun Mi P Pro Mini Pack

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0142 · 43bf0b

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_mi_p_pro_mini_pack_sparkfun_mi_p_pro_mini_pack_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mi_p_pro_mini_pack_sparkfun_mi_p_pro_mini_pack_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 41.42 × 63.77 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | FTDI Basic | 2 → TXO_PROG, 3 → RXI_PROG | Signal names on the same connector | [B25](../../../functional_block_connector_uart/example/example_0014/README.md) |
| JP11 | M04JST | 2 → RXI_MIP, 3 → TXO_MIP | Signal names on the same connector | [B24](../../../functional_block_connector_jst/example/example_0089/README.md) |
| JP7 | M12PTH | 11 → RXI, 12 → TXO | Signal names on the same connector | [B23](../../../functional_block_connector_header/example/example_2228/README.md) |
| U1 | ATMEGA328 | 30 → RXI, 31 → TXO | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0015/README.md) |
| U3 | TS3USB221A | 7 → TXO, 8 → RXI | Signal names on the same device | [B1](../../../functional_block_communication_uart_multiplexer/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Sparkfun Mi P Pro Mini Pack](summary.svg)](summary.svg)
<!-- atlas-category:end -->
