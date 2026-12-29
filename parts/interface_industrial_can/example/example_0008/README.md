<!-- atlas-category:start -->
# CAN · CANdiy-FD-Shield_v11

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Field buses](../../../interface_industrial/README.md) / [CAN](../../README.md)

interface_industrial_can · example_0008 · 809c12

CAN high and CAN low form the differential bus. Check the transceiver and termination separately.

[Board overview](../../../oomp_project_github_watterott_candiy_shield_candiy_fd_shield_current/README.md) · [Board pattern](../../../board_pattern_interface_can/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_candiy_shield_candiy_fd_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 69.8118 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CAN1 | RJ45-6L-B | 1 → CANH, 2 → CANL | Signal names on the same connector | [B4](../../../functional_block_connector_rj45/example/example_0004/README.md) |
| CAN2 | RJ45-6L-B | 1 → CANH, 2 → CANL | Signal names on the same device | [B4](../../../functional_block_connector_rj45/example/example_0004/README.md) |
| IC3 | MCP2562FDT-E/SN | 6 → CANL, 7 → CANH | Signal names on the same device | [B3](../../../functional_block_communication_can_bus/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![CAN on CANdiy-FD-Shield_v11](summary.svg)](summary.svg)
<!-- atlas-category:end -->
