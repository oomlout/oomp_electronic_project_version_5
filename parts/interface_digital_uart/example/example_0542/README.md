<!-- atlas-category:start -->
# UART · lg_hvac_esp32

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0542 · 49f263

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_jan_m321_esphome_lg_controller_lg_hvac_esp32_current/README.md) · [Board pattern](../../../board_pattern_interface_bus_adapter/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_jan_m321_esphome_lg_controller_lg_hvac_esp32_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 50.8 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | Conn_01x16 | 5 → RXD, 6 → TXD | Signal names on the same connector | [B4](../../../functional_block_connector_uart_header/example/example_0005/README.md) |
| U2 | TJA1027 | 1 → RXD, 4 → TXD | Signal names on the same device | [B1](../../../functional_block_communication_lin/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on lg_hvac_esp32](summary.svg)](summary.svg)
<!-- atlas-category:end -->
