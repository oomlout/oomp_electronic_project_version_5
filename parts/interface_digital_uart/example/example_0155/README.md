<!-- atlas-category:start -->
# UART · Teensy 3 1 XBee Adapter

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0155 · 499383

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_teensy_3_1_xbee_adapter_teensy_3_1_xbee_adapter_current/README.md) · [Board pattern](../../../board_pattern_host_shield_teensy_xbee/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_teensy_3_1_xbee_adapter_teensy_3_1_xbee_adapter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 33.02 × 86.36 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | TEENSY-3.1NOSILK | 0 → UART_RX, 1 → UART_TX, 7 → 7/RX3, 8 → 8/TX3, 9 → 9/RX2, 10 → 10/TX2/CS | Signal names on the same connector | [B15](../../../functional_block_connector_host_teensy/example/example_0001/README.md) |
| JP4 | DNP | 2 → UART_RX, 3 → UART_TX, 9 → 7/RX3, 10 → 8/TX3, 11 → 9/RX2, 12 → 10/TX2/CS | Signal names on the same connector | [B8](../../../functional_block_connector_contact/example/example_0143/README.md) |
| S2 | DPDT | 1 → UART_RX, 4 → UART_TX | Signal names on the same device | [B1](../../../functional_block_communication_uart_selector/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Teensy 3 1 XBee Adapter](summary.svg)](summary.svg)
<!-- atlas-category:end -->
