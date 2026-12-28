<!-- atlas-category:start -->
# CAN · Adafruit RP2040 CAN Bus Feather

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Field buses](../../../interface_industrial/README.md) / [CAN](../../README.md)

interface_industrial_can · example_0001 · 02a790

CAN high and CAN low form the differential bus. Check the transceiver and termination separately.

[Board overview](../../../oomp_project_github_adafruit_adafruit_rp2040_can_bus_feather_pcb_adafruit_rp2040_can_bus_feather_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_rp2040_can_bus_feather_pcb_adafruit_rp2040_can_bus_feather_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | PESD1CAN | 1 → CAN_H, 2 → CAN_L | Signal names on the same device | [B60](../../../functional_block_protection_transient_suppression/example/example_0001/README.md) |
| IC4 | MCP25625 | 12 → CAN_L, 13 → CAN_H | Signal names on the same device | [B33](../../../functional_block_communication_can_controller/example/example_0001/README.md) |
| NEOPIX1 | 3.5mm | 1 → CAN_L, 3 → CAN_H | Signal names on the same connector | [B38](../../../functional_block_connector_terminal/example/example_0068/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![CAN on Adafruit RP2040 CAN Bus Feather](summary.svg)](summary.svg)
<!-- atlas-category:end -->
