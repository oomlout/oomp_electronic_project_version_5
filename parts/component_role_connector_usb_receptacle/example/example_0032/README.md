<!-- atlas-category:start -->
# USB receptacle · Lumi Drive

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0032 · 16af89

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_lumi_drive_lumi_drive_current/README.md) · [Board pattern](../../../board_pattern_lighting_controller_spi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lumi_drive_lumi_drive_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J8 | USB_C16PIN | A5 → Net-(J8-CC1), A6 → USB_D+, A7 → USB_D-, B5 → Net-(J8-CC2), B6 → USB_D+, B7 → USB_D-, GND → GND, GND2 → GND, SHLD1 → SHIELD, SHLD2 → SHIELD, SHLD3 → SHIELD, SHLD4 → SHIELD, SHLD5 → SHIELD, SHLD6 → SHIELD, SHLD7 → SHIELD, SHLD8 → SHIELD, VBUS1 → V_USB, VBUS2 → V_USB | USB connector candidate with data pair | [B19](../../../functional_block_connector_usb/example/example_0200/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
