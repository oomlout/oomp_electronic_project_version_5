<!-- atlas-category:start -->
# USB receptacle · rp2040_stamp_sculpt_interface

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0286 · ad5796

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_techberet_msft_sculpt_rp2040_stamp_hw_rp2040_stamp_sculpt_interface_current/README.md) · [Board pattern](../../../board_pattern_adapter_usb/example/example_0015/README.md) · [Source pins and placement](../../../oomp_project_github_techberet_msft_sculpt_rp2040_stamp_hw_rp2040_stamp_sculpt_interface_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB4110GFA | A5 → Net-(J1-CC1), A6 → USB_D+, A7 → USB_D-, B5 → Net-(J1-CC2), B6 → USB_D+, B7 → USB_D-, S1 → GND, S2 → GND, S3 → GND, S4 → GND, A4/B9 → VBUS, B4/A9 → VBUS, A1/B12 → GND, B1/A12 → GND | USB connector candidate with data pair | [B1](../../../functional_block_connector_usb_type_c/example/example_0027/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
