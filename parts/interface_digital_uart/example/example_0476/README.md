<!-- atlas-category:start -->
# UART · Satellite Transceiver Breakout Swarm M138

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0476 · e8a91b

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_satellite_transceiver_swarm_m138_satellite_transceiver_breakout_swarm_m138_current/README.md) · [Board pattern](../../../board_pattern_interface_satellite/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_satellite_transceiver_swarm_m138_satellite_transceiver_breakout_swarm_m138_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 35.56 × 88.9 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| RXI0 | JUMPER-COMBO_2_NC_TRACE | 1 → CH340_TXO, 2 → RXI, 3 → CH340_TXO, 4 → RXI | Signal names on the same device | [B19](../../../functional_block_configuration_strap/example/example_1044/README.md) |
| TXO0 | JUMPER-COMBO_2_NC_TRACE | 1 → TXO, 2 → CH340_RXI, 3 → TXO, 4 → CH340_RXI | Signal names on the same device | [B20](../../../functional_block_configuration_strap/example/example_1045/README.md) |
| U1 | CH340E_MSOP10 | 8 → CH340_TXO, 9 → CH340_RXI | Signal names on the same device | [B1](../../../functional_block_communication_usb_uart_ch340/example/example_0031/README.md) |
| U2 | SWARM_M138_TRANSCEIVER_MAIN | 11 → RXI, 13 → TXO, 17 → TX/~{RX} | Signal names on the same device | [B18](../../../functional_block_communication_satellite_m138/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Satellite Transceiver Breakout Swarm M138](summary.svg)](summary.svg)
<!-- atlas-category:end -->
