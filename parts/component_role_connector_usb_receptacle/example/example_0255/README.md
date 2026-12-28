<!-- atlas-category:start -->
# USB receptacle · Adafruit Feather RP2040 Prop Maker

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0255 · ef9673

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_rp2040_prop_maker_feather_pcb_adafruit_feather_rp2040_prop_maker_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_rp2040_prop_maker_feather_pcb_adafruit_feather_rp2040_prop_maker_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| X6 | USB Type C | A5 → CC1, A6 → USB_D+, A7 → USB_D-, B5 → CC2, B6 → USB_D+, B7 → USB_D-, A4B9 → VBUS, B4A9 → VBUS, A1B12 → GND, B1A12 → GND | USB connector candidate with data pair | [B42](../../../functional_block_connector_usb/example/example_0055/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
