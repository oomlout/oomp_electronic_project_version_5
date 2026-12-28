<!-- atlas-category:start -->
# CAN · Adafruit CAN Bus Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Field buses](../../../interface_industrial/README.md) / [CAN](../../README.md)

interface_industrial_can · example_0004 · 772258

CAN high and CAN low form the differential bus. Check the transceiver and termination separately.

[Board overview](../../../oomp_project_github_adafruit_adafruit_can_bus_feather_wing_pcb_adafruit_can_bus_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_interface_shield_can/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_can_bus_feather_wing_pcb_adafruit_can_bus_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8008 × 22.8608 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | PESD1CAN | 1 → CAN_L, 2 → CAN_H | Signal names on the same device | [B27](../../../functional_block_protection_transient_suppression/example/example_0003/README.md) |
| IC1 | TJA1051T/3 | 6 → CAN_L, 7 → CAN_H | Signal names on the same device | [B9](../../../functional_block_communication_can_bus_tja1051/example/example_0001/README.md) |
| NEOPIX1 | 3.5mm | 1 → CAN_L, 3 → CAN_H | Signal names on the same connector | [B18](../../../functional_block_connector_terminal/example/example_0068/README.md) |
| X2 | DE-9 | 2 → CAN_L, 7 → CAN_H | Signal names on the same connector | [B13](../../../functional_block_connector_can/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![CAN on Adafruit CAN Bus Feather Wing](summary.svg)](summary.svg)
<!-- atlas-category:end -->
