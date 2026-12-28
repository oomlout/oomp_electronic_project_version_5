<!-- atlas-category:start -->
# USB receptacle · Adafruit Metro RP2040

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0152 · 89d7b0

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_metro_rp2040_pcb_adafruit_metro_rp2040_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_metro_rp2040_pcb_adafruit_metro_rp2040_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| X3 | USB Type C | A5 → CC1, A6 → USB_D+, A7 → USB_D-, B5 → CC2, B6 → USB_D+, B7 → USB_D-, A4B9 → VBUS_UNFUSE, B4A9 → VBUS_UNFUSE, A1B12 → GND, B1A12 → GND | USB connector candidate with data pair | [B30](../../../functional_block_connector_usb/example/example_0096/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
