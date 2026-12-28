<!-- atlas-category:start -->
# USB receptacle · Adafruit Circuit Playground Bluefruit

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0155 · 8d11ce

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_circuit_playground_bluefruit_pcb_adafruit_circuit_playground_bluefruit_current/README.md) · [Board pattern](../../../board_pattern_controller_wearable/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_circuit_playground_bluefruit_pcb_adafruit_circuit_playground_bluefruit_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CN1 | MicroB USB | D+ → D+, D- → D-, GND → GND, VBUS → VBUS, BASE@1 → GND, BASE@2 → GND, SPRT@1 → GND, SPRT@2 → GND, SPRT@3 → GND, SPRT@4 → GND | USB connector candidate with data pair | [B40](../../../functional_block_connector_usb/example/example_0100/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
