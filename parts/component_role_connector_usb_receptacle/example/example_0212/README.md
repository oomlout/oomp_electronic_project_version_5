<!-- atlas-category:start -->
# USB receptacle · Metro Mini 328 STEMMA QT

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0212 · c07e74

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_mini_328_stemma_qt_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0024/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_mini_328_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| X3 | USB C | A5 → Net-(X3-CC1), A6 → D+, A7 → D-, B5 → Net-(X3-CC2), B6 → D+, B7 → D-, A4B9 → VBUS, B4A9 → VBUS, A1B12 → GND, B1A12 → GND | USB connector candidate with data pair | [B18](../../../functional_block_connector_usb/example/example_0139/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
