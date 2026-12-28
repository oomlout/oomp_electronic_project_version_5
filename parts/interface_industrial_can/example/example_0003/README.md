<!-- atlas-category:start -->
# CAN · Adafruit CAN Pal Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Field buses](../../../interface_industrial/README.md) / [CAN](../../README.md)

interface_industrial_can · example_0003 · 468122

CAN high and CAN low form the differential bus. Check the transceiver and termination separately.

[Board overview](../../../oomp_project_github_adafruit_adafruit_can_pal_pcb_adafruit_can_pal_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_can_pal_pcb_adafruit_can_pal_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 20.32 × 20.32 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | TJA1051T/3 | 6 → CAN_L, 7 → CAN_H | Signal names on the same device | [B3](../../../functional_block_communication_can_transceiver/example/example_0002/README.md) |
| JP2 | HEADER-1X770MIL | 1 → CAN_L, 2 → CAN_H | Signal names on the same connector | [B4](../../../functional_block_connector_header/example/example_0394/README.md) |
| SW2 | EG1390 | O1 → CAN_H, O2 → CAN_L | Signal names on the same device | [B1](../../../functional_block_communication_can_split_termination/example/example_0001/README.md) |
| X4 | 3.5mm Terminal | 1 → CAN_L, 3 → CAN_H | Signal names on the same connector | [B5](../../../functional_block_connector_terminal/example/example_0048/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![CAN on Adafruit CAN Pal Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
