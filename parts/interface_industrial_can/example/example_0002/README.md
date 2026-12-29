<!-- atlas-category:start -->
# CAN · Adafruit Pi Cowbell CAN Bus

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Field buses](../../../interface_industrial/README.md) / [CAN](../../README.md)

interface_industrial_can · example_0002 · 411239

CAN high and CAN low form the differential bus. Check the transceiver and termination separately.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_can_bus_pcb_adafruit_pi_cowbell_can_bus_current/README.md) · [Board pattern](../../../board_pattern_interface_can/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_can_bus_pcb_adafruit_pi_cowbell_can_bus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 52.07 × 20.32 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CAN0 | 3.5mm | 1 → CAN_L, 3 → CAN_H | Signal names on the same connector | [B12](../../../functional_block_connector_can/example/example_0001/README.md) |
| D1 | PESD1CAN | 1 → CAN_L, 2 → CAN_H | Signal names on the same device | [B4](../../../functional_block_protection_can/example/example_0001/README.md) |
| IC1 | TJA1051T/3 | 6 → CAN_L, 7 → CAN_H | Signal names on the same device | [B8](../../../functional_block_communication_can_transceiver/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![CAN on Adafruit Pi Cowbell CAN Bus](summary.svg)](summary.svg)
<!-- atlas-category:end -->
