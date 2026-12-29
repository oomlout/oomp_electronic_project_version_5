<!-- atlas-category:start -->
# CAN · Adafruit CAN Bus BFF

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Field buses](../../../interface_industrial/README.md) / [CAN](../../README.md)

interface_industrial_can · example_0006 · d66458

CAN high and CAN low form the differential bus. Check the transceiver and termination separately.

[Board overview](../../../oomp_project_github_adafruit_adafruit_can_bus_bff_pcb_adafruit_can_bus_bff_current/README.md) · [Board pattern](../../../board_pattern_interface_can/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_can_bus_bff_pcb_adafruit_can_bus_bff_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 17.78 × 20.701 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | PESD1CAN_SOT23R | 1 → CAN_H, 2 → CAN_L | Signal names on the same device | [B3](../../../functional_block_protection_can/example/example_0002/README.md) |
| IC4 | MCP25625 | 12 → CAN_L, 13 → CAN_H | Signal names on the same device | [B6](../../../functional_block_communication_can_mcp25625/example/example_0001/README.md) |
| NEO0 | JST PH 3 | 2 → CAN_H, 3 → CAN_L | Signal names on the same connector | [B11](../../../functional_block_connector_can/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![CAN on Adafruit CAN Bus BFF](summary.svg)](summary.svg)
<!-- atlas-category:end -->
