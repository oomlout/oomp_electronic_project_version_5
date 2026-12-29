<!-- atlas-category:start -->
# UART · Adafruit Pi Cowbell CAN Bus

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0139 · 411239

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_can_bus_pcb_adafruit_pi_cowbell_can_bus_current/README.md) · [Board pattern](../../../board_pattern_interface_can/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_can_bus_pcb_adafruit_pi_cowbell_can_bus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 52.07 × 20.32 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | TJA1051T/3 | 1 → CAN_TX, 4 → CAN_RX | Signal names on the same device | [B8](../../../functional_block_communication_can_transceiver/example/example_0001/README.md) |
| IC2 | MCP2515/ST | 1 → CAN_TX, 2 → CAN_RX | Signal names on the same device | [B7](../../../functional_block_communication_can_mcp2515/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit Pi Cowbell CAN Bus](summary.svg)](summary.svg)
<!-- atlas-category:end -->
