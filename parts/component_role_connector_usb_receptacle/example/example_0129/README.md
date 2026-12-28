<!-- atlas-category:start -->
# USB receptacle · Adafruit Neo Trellis M4

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0129 · 726526

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_neo_trellis_m4_pcb_and_enclosure_adafruit_neo_trellis_m4_current/README.md) · [Board pattern](../../../board_pattern_controller_keypad/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_neo_trellis_m4_pcb_and_enclosure_adafruit_neo_trellis_m4_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| X3 | microUSB | D+ → D+, D- → D-, GND → GND, VBUS → Net-(PTC1-Pad2), BASE@1 → GND, BASE@2 → GND, SPRT@1 → GND, SPRT@2 → GND, SPRT@3 → GND, SPRT@4 → GND | USB connector candidate with data pair | [B65](../../../functional_block_connector_usb/example/example_0081/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
