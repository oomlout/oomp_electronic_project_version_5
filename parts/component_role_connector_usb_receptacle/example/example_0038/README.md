<!-- atlas-category:start -->
# USB receptacle · Adafruit Fruit Jam

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0038 · 1eab69

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/README.md) · [Board pattern](../../../board_pattern_controller_computer/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| X2 | USB_TYPEA | D+ → D+1, D- → D-1, S1 → GND, S2 → GND, GND → GND, VBUS → VBUS | USB connector candidate with data pair | [B63](../../../functional_block_connector_usb/example/example_0020/README.md) |
| X3 | USB Type C | A5 → CC1, A6 → USB_D+, A7 → USB_D-, B5 → CC2, B6 → USB_D+, B7 → USB_D-, A4B9 → VUSB, B4A9 → VUSB, A1B12 → GND, B1A12 → GND | USB connector candidate with data pair | [B1](../../../functional_block_connector_usb/example/example_0019/README.md) |
| X5 | USB_TYPEA | D+ → D+2, D- → D-2, S1 → GND, S2 → GND, GND → GND, VBUS → VBUS | USB connector candidate with data pair | [B64](../../../functional_block_connector_usb/example/example_0021/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
