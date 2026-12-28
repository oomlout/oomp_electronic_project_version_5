<!-- atlas-category:start -->
# CAN · Spark Fun CAN Bus Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Field buses](../../../interface_industrial/README.md) / [CAN](../../README.md)

interface_industrial_can · example_0007 · fbb75d

CAN high and CAN low form the differential bus. Check the transceiver and termination separately.

[Board overview](../../../oomp_project_github_sparkfun_can_bus_shield_spark_fun_can_bus_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_can_bus/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_can_bus_shield_spark_fun_can_bus_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 53.34 × 59.69 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D5 | PESD1CAN | 1 → CANH, 2 → CANL | Signal names on the same device | [B2](../../../functional_block_communication_can_bus_mcp2551/example/example_0001/README.md) |
| JP5 | DNP | 3 → CANH, 4 → CANL | Signal names on the same connector | [B18](../../../functional_block_connector_header/example/example_3023/README.md) |
| U5 | MCP2551 | 6 → CANL, 7 → CANH | Signal names on the same device | [B2](../../../functional_block_communication_can_bus_mcp2551/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![CAN on Spark Fun CAN Bus Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
