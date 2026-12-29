<!-- atlas-category:start -->
# USB receptacle · usb-sniffer-lite

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0284 · b40781

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_ataradov_usb_sniffer_lite_usb_sniffer_lite_current/README.md) · [Board pattern](../../../board_pattern_interface_bus_analyzer/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_ataradov_usb_sniffer_lite_usb_sniffer_lite_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB-C | S1 → GND, S2 → GND, S3 → GND, S4 → GND, CC1 → Net-(J1-PadCC1), CC2 → Net-(J1-PadCC2), D+1 → /USB_DP, D+2 → /USB_DP, D-1 → /USB_DM, D-2 → /USB_DM, GND1 → GND, GND2 → GND, VBUS1 → VBUS, VBUS2 → VBUS | USB connector candidate with data pair | [B3](../../../functional_block_connector_usb_type_c/example/example_0011/README.md) |
| J2 | USB-A | D+ → /TARGET_DP, D- → /TARGET_DM, GND → GND, MH1 → GND, MH2 → GND, VBUS → VBUS | USB connector candidate with data pair | [B4](../../../functional_block_connector_usb_type_a/example/example_0002/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
