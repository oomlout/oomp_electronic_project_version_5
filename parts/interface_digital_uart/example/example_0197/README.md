<!-- atlas-category:start -->
# UART · P8 X32 A Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0197 · 5c0304

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_p8_x32_a_breakout_p8_x32_a_breakout_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_p8_x32_a_breakout_p8_x32_a_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 63.5 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | PropPlug | 3 → RX, 4 → TX | Signal names on the same connector | [B11](../../../functional_block_connector_header/example/example_1938/README.md) |
| JP3 | M20 | 1 → RX, 2 → TX | Signal names on the same connector | [B10](../../../functional_block_connector_header/example/example_1937/README.md) |
| JP9 | FTDI_BASICPTH | RXI → TX, TXO → RX | Signal names on the same connector | [B12](../../../functional_block_connector_uart/example/example_0021/README.md) |
| U1 | P8X32A-Q44 | 37 → TX, 38 → RX | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_p8x32a/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on P8 X32 A Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
