<!-- atlas-category:start -->
# USB receptacle · Adafruit HUSB238 USB C PD Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0268 · fa3245

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_usb_type_c_power_delivery_dummy_breakout_pcb_adafruit_husb238_usb_c_pd_breakout_current/README.md) · [Board pattern](../../../board_pattern_power_converter_usb_pd/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_usb_type_c_power_delivery_dummy_breakout_pcb_adafruit_husb238_usb_c_pd_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| X1 | USB Type C | A5 → CC1, A6 → D+, A7 → D-, B5 → CC2, B6 → D+, B7 → D-, A4B9 → VBUS, B4A9 → VBUS, A1B12 → GND, B1A12 → GND | USB connector candidate with data pair | [B9](../../../functional_block_connector_usb/example/example_0063/README.md) |
| X3 | HUSB238 | 1 → Net-(X3-VIN), 2 → D+, 3 → D-, 4 → CC1, 5 → CC2, 6 → SDA, 7 → SCL, 8 → Net-(X3-VSET), 9 → Net-(X3-ISET), 10 → Net-(X3-GATE), GND → GND | USB connector candidate with data pair | [B5](../../../functional_block_communication_usb_pd_husb238/example/example_0002/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
