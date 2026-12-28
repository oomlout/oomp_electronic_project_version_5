<!-- atlas-category:start -->
# USB receptacle · Dual Port Logging Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0271 · fb2b56

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_thing_plus_dual_port_logging_shield_dual_port_logging_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_data_logger/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_thing_plus_dual_port_logging_shield_dual_port_logging_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB_C_4-LAYER_PADS | A5 → Net-(J1-CC1), A6 → D+_IN, A7 → D-_IN, B5 → Net-(J1-CC2), B6 → D+_IN, B7 → D-_IN, GND → GND, GND2 → GND, SHLD1 → Net-(J1-SHLD-PadSHLD1), SHLD2 → Net-(J1-SHLD-PadSHLD1), SHLD3 → Net-(J1-SHLD-PadSHLD1), SHLD4 → Net-(J1-SHLD-PadSHLD1), VBUS1 → V_USB, VBUS2 → V_USB | USB connector candidate with data pair | [B1](../../../functional_block_connector_usb/example/example_0387/README.md) |
| JP4 | USB_SOLDER_PADS | D+ → D+_IN, D- → D-_IN, GND → GND, VBUS → V_USB | USB connector candidate with data pair | [B51](../../../functional_block_connector_contact/example/example_0436/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
