<!-- atlas-category:start -->
# USB receptacle · Base Block

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0278 · ff5855

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_edison_base_block_base_block_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_uart/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_edison_base_block_base_block_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U3 | USB-ABCONN-11794 | D+1 → USB_DP, D-1 → USB_DN, ID1 → USB_ID, GND1 → GND, VBUS1 → USB_VBUS | USB connector candidate with data pair | [B14](../../../functional_block_connector_usb/example/example_0394/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
