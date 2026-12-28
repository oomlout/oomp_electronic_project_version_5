<!-- atlas-category:start -->
# USB receptacle · Adafruit Sunken USB Type C Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0150 · 86e26b

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_sunken_usb_type_c_breakout_pcb_adafruit_sunken_usb_type_c_breakout_current/README.md) · [Board pattern](../../../board_pattern_passive_adapter_usb/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_sunken_usb_type_c_breakout_pcb_adafruit_sunken_usb_type_c_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| X1 | USB Type C | A5 → CC1, A6 → D+, A7 → D-, A8 → SBU1, B5 → CC2, B6 → D+, B7 → D-, B8 → SBU2, A4B9 → VBUS, B4A9 → VBUS, A1B12 → GND, B1A12 → GND | USB connector candidate with data pair | [B4](../../../functional_block_connector_usb/example/example_0092/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
