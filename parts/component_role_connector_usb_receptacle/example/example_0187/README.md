<!-- atlas-category:start -->
# USB receptacle · Adafruit Sparkle Motion WLED Friend

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0187 · a893dc

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_sparkle_motion_pcb_adafruit_sparkle_motion_wled_friend_current/README.md) · [Board pattern](../../../board_pattern_lighting_controller/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_sparkle_motion_pcb_adafruit_sparkle_motion_wled_friend_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| X3 | HUSB238 | 1 → Net-(X3-VIN), 4 → CC1, 5 → CC2, 6 → SDA, 7 → SCL, 8 → Net-(SW3A-P), 9 → Net-(X3-ISET), 10 → Net-(X3-GATE), GND → GND | USB connector candidate with configuration channel | [B25](../../../functional_block_communication_usb_pd/example/example_0001/README.md) |
| X5 | USB Type C | A5 → CC1, A6 → D+, A7 → D-, B5 → CC2, B6 → D+, B7 → D-, A4B9 → VBUS1, B4A9 → VBUS1, A1B12 → GND, B1A12 → GND | USB connector candidate with data pair | [B31](../../../functional_block_connector_usb/example/example_0120/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
