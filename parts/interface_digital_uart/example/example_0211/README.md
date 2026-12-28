<!-- atlas-category:start -->
# UART · Red Board Turbo

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0211 · 639bac

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_red_board_turbo_red_board_turbo_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_turbo_red_board_turbo_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 58.42 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP7 | ARDUINO_UNO_R3LOCK_HOLES | D0 → D0/RXI, D1 → D1/TXO | Signal names on the same connector | [B24](../../../functional_block_connector_arduino/example/example_0042/README.md) |
| U4 | ATSAMD21G-A | 15 → D1/TXO, 16 → D0/RXI, 39 → TX_LED, 46 → RX_LED/SWDIO | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Red Board Turbo](summary.svg)](summary.svg)
<!-- atlas-category:end -->
