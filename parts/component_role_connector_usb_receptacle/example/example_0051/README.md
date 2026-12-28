<!-- atlas-category:start -->
# USB receptacle · Adafruit QT2040 Trinkey

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0051 · 2b7d51

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_trinkey_qt2040_pcb_adafruit_qt2040_trinkey_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_trinkey_qt2040_pcb_adafruit_qt2040_trinkey_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| X1 | USB_TYPEAPCB | GND → GND, VCC → +5V, USB_NEG → USB_D-, USB_PLUS → USB_D+ | USB connector candidate with data pair | [B3](../../../functional_block_communication_usb_filter/example/example_0003/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
