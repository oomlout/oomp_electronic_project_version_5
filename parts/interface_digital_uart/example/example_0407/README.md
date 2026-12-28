<!-- atlas-category:start -->
# UART · n RF9160 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0407 · c3fda1

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_n_rf9160_thing_plus_n_rf9160_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_radio_cellular/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_n_rf9160_thing_plus_n_rf9160_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | CON-HEADER-1X16-MALE-PIN | 14 → P0.23/RX, 15 → P0.24/TX | Signal names on the same connector | [B53](../../../functional_block_connector_header/example/example_2638/README.md) |
| U1 | MOD-NRF9160-SICA-R | 2 → P0.05/USB_UART_RX, 3 → P0.06/USB_UART_TX, 39 → P0.23/RX, 40 → P0.24/TX | Signal names on the same device | [B48](../../../functional_block_communication_cellular/example/example_0006/README.md) |
| U5 | IC-CP2102N-A02-GQFN24R | 20 → P0.06/USB_UART_TX, 21 → P0.05/USB_UART_RX | Signal names on the same device | [B49](../../../functional_block_communication_usb_uart_cp2102/example/example_0011/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on n RF9160 Thing Plus](summary.svg)](summary.svg)
<!-- atlas-category:end -->
