<!-- atlas-category:start -->
# UART · Serial LCD Kit

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0196 · 5abc24

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_serial_lcd_kit_serial_lcd_kit_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_uart/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_serial_lcd_kit_serial_lcd_kit_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 78.74 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | ATmega328-DIP-Prgrammed | 2 → RX, 3 → TX | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atmega328/example/example_0020/README.md) |
| JP4 | M06SIP | 2 → TX, 3 → RX | Signal names on the same connector | [B10](../../../functional_block_connector_uart/example/example_0019/README.md) |
| JP5 | M08 | 3 → RX, 4 → TX | Signal names on the same connector | [B7](../../../functional_block_connector_header/example/example_1934/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Serial LCD Kit](summary.svg)](summary.svg)
<!-- atlas-category:end -->
