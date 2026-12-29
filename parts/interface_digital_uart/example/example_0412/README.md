<!-- atlas-category:start -->
# UART · F9 P Carrier Board

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0412 · c66d18

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_gnss_f9_p_carrier_board_f9_p_carrier_board_current/README.md) · [Board pattern](../../../board_pattern_adapter_carrier/example/example_0014/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_gnss_f9_p_carrier_board_f9_p_carrier_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 56.896 × 66.04 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J10 | CONN_12NO_SILK | 5 → TX_READY, 11 → RXI/SDI, 12 → TXO/SDO | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0160/README.md) |
| J6 | MICROMOD-2222-C | 10 → TX_READY, 17 → RXI/SDI, 19 → TXO/SDO, 20 → TXO2, 22 → RXI2, 59 → RXI/SDI, 61 → TXO/SDO | Signal names on the same connector | [B42](../../../functional_block_connector_socket_micromod/example/example_0009/README.md) |
| J9 | CONN_06NO_SILK_NO_POP | 4 → RXI2, 5 → TXO2 | Signal names on the same connector | [B40](../../../functional_block_connector_header/example/example_2651/README.md) |
| R12 | 33 | P5 → TXO/SDO, P6 → RXI/SDI | Signal names on the same device | [B4](../../../functional_block_configuration_resistor_network/example/example_0366/README.md) |
| R13 | 33 | P7 → RXI2, P8 → TXO2 | Signal names on the same device | [B5](../../../functional_block_configuration_resistor_network/example/example_0367/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on F9 P Carrier Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
