<!-- atlas-category:start -->
# UART · Adafruit CAN Bus Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0252 · 772258

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_can_bus_feather_wing_pcb_adafruit_can_bus_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_interface_shield_can/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_can_bus_feather_wing_pcb_adafruit_can_bus_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8008 × 22.8608 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | TJA1051T/3 | 1 → CAN_TX, 4 → CAN_RX | Signal names on the same device | [B9](../../../functional_block_communication_can_bus_tja1051/example/example_0001/README.md) |
| IC2 | MCP2515/SO | 1 → CAN_TX, 2 → CAN_RX | Signal names on the same device | [B8](../../../functional_block_communication_can_bus_mcp2515/example/example_0001/README.md) |
| JP1 | HEADER-1X16ROUND | 2 → TX, 3 → RX | Signal names on the same connector | [B16](../../../functional_block_connector_header/example/example_0595/README.md) |
| MS1 | FEATHERWING_NODIM | 14 → RX, 15 → TX | Signal names on the same connector | [B14](../../../functional_block_connector_feather/example/example_0008/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit CAN Bus Feather Wing](summary.svg)](summary.svg)
<!-- atlas-category:end -->
