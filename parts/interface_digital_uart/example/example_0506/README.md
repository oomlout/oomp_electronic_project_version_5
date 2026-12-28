<!-- atlas-category:start -->
# UART · Adafruit Grand Central M4 Express

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0506 · f63960

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_grand_central_pcb_adafruit_grand_central_m4_express_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0019/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_grand_central_pcb_adafruit_grand_central_m4_express_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 101.6 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U$1 | SAMD51PXXA | 41 → UART1_TX, 42 → UART1_RX, 76 → UART2_TX, 77 → UART2_RX, 82 → UART3_TX, 83 → UART3_RX | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_samd51/example/example_0001/README.md) |
| UART0 | 20610 | 1 → UART3_TX, 2 → UART3_RX, 3 → UART2_TX, 4 → UART2_RX, 5 → UART1_TX, 6 → UART1_RX | Signal names on the same connector | [B22](../../../functional_block_connector_header/example/example_1235/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit Grand Central M4 Express](summary.svg)](summary.svg)
<!-- atlas-category:end -->
