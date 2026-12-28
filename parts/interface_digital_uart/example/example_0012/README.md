<!-- atlas-category:start -->
# UART · Pico Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0012 · 05fc76

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_pico_board_pico_board_current/README.md) · [Board pattern](../../../board_pattern_sensor_interface_usb/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pico_board_pico_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 110.499 × 59.055 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | FT232RLSSOP | 1 → RXI, 5 → TXO | Signal names on the same device | [B16](../../../functional_block_communication_usb_uart_ft232/example/example_0004/README.md) |
| U2 | ATMEGA328 | 30 → RXI, 31 → TXO | Signal names on the same device | [B9](../../../functional_block_controller_microcontroller_atmega328/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Pico Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
