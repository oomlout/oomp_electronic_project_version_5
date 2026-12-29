<!-- atlas-category:start -->
# UART · pt1

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0520 · fad230

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_electrolama_pt1_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_hub/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_electrolama_pt1_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 18 × 46 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | CH343P | 4 → /TX_OUT, 5 → /RX_IN | Signal names on the same device | [B11](../../../functional_block_communication_usb_uart_ch343/example/example_0005/README.md) |
| J1 | CONN_06LOCK | 2 → /RX_IN, 3 → /TX_OUT | Signal names on the same connector | [B13](../../../functional_block_connector_header/example/example_1288/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on pt1](summary.svg)](summary.svg)
<!-- atlas-category:end -->
