<!-- atlas-category:start -->
# UART · CP2102N-Breakout_v10

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0547 · dc450d

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_watterott_cp2102_n_breakout_cp2102_n_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_uart/example/example_0025/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_cp2102_n_breakout_cp2102_n_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 29 × 16 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| FTDI0 | FTDI | 4-TXO → TXO, 5-RXI → RXI | Signal names on the same connector | [B4](../../../functional_block_connector_header_power_data/example/example_0053/README.md) |
| IC1 | CP2102N-QFN24 | 20 → RXD, 21 → TXD_LV | Signal names on the same device | [B2](../../../functional_block_communication_usb_uart/example/example_0012/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on CP2102N-Breakout_v10](summary.svg)](summary.svg)
<!-- atlas-category:end -->
