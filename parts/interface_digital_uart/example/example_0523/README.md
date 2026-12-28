<!-- atlas-category:start -->
# UART · Spark Fun CAN Bus Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0523 · fbb75d

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_can_bus_shield_spark_fun_can_bus_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_can_bus/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_can_bus_shield_spark_fun_can_bus_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 53.34 × 59.69 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | ARDUINO_R3_SHIELD | RX → RX, TX → TX | Signal names on the same connector | [B15](../../../functional_block_connector_arduino/example/example_0061/README.md) |
| U4 | MCP2515 | 1 → CAN_TXD, 2 → CAN_RXD | Signal names on the same device | [B8](../../../functional_block_communication_can_bus_mcp2515/example/example_0002/README.md) |
| U5 | MCP2551 | 1 → CAN_TXD, 4 → CAN_RXD | Signal names on the same device | [B2](../../../functional_block_communication_can_bus_mcp2551/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun CAN Bus Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
