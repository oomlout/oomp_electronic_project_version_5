<!-- atlas-category:start -->
# USB receptacle · USB C Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0040 · 200d87

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_usb_c_breakout_usb_c_breakout_current/README.md) · [Board pattern](../../../board_pattern_passive_adapter_usb/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_usb_c_breakout_usb_c_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | USB_C16PIN | A5 → CC1, A6 → D+, A7 → D-, B5 → CC2, B6 → D+, B7 → D-, GND → GND, GND2 → GND, SHLD1 → SHLD, SHLD2 → SHLD, SHLD3 → SHLD, SHLD4 → SHLD, SHLD5 → SHLD, SHLD6 → SHLD, SHLD7 → SHLD, SHLD8 → SHLD, VBUS1 → VBUS, VBUS2 → VBUS | USB connector candidate with data pair | [B4](../../../functional_block_connector_usb/example/example_0207/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
