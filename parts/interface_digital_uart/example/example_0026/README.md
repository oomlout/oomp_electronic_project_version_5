<!-- atlas-category:start -->
# UART · picodvi

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0026 · 0d6455

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_pico_dvi_picodvi_current/README.md) · [Board pattern](../../../board_pattern_unclassified_pcb_only/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_pico_dvi_picodvi_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50 × 30 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | Conn_01x05 | 1 → /UART_RX, 2 → /UART_TX | Signal names on the same connector | [B11](../../../functional_block_connector_header/example/example_0064/README.md) |
| U1 | RP2040 | 27 → /UART_TX, 28 → /UART_RX | Signal names on the same device | [B37](../../../functional_block_controller_microcontroller/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on picodvi](summary.svg)](summary.svg)
<!-- atlas-category:end -->
