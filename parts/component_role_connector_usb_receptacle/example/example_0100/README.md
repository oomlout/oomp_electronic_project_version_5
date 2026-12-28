<!-- atlas-category:start -->
# USB receptacle · Adafruit Feather RP2040 Adalogger

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0100 · 52d1e8

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_adalogger_pcb_adafruit_feather_rp2040_adalogger_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_adalogger_pcb_adafruit_feather_rp2040_adalogger_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| X6 | USB Type C | A5 → CC1, A6 → USB_D+, A7 → USB_D-, B5 → CC2, B6 → USB_D+, B7 → USB_D-, A4B9 → VBUS, B4A9 → VBUS, A1B12 → GND, B1A12 → GND | USB connector candidate with data pair | [B3](../../../functional_block_connector_usb/example/example_0062/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
