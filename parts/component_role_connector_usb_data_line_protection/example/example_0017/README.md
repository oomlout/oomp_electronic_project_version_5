<!-- atlas-category:start -->
# USB data-line protection device · Adafruit Newxie Nine Controller Board - No Displays Included

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB data-line protection device](../../README.md)

component_role_connector_usb_data_line_protection · example_0017 · cef1e7

Diverts transient energy away from the data interface.

[Board overview](../../../oomp_project_github_adafruit_adafruit_newxie_nine_controller_board_pcb_adafruit_newxie_nine_controller_board_rev_a_current/README.md) · [Board pattern](../../../board_pattern_display_spi/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_newxie_nine_controller_board_pcb_adafruit_newxie_nine_controller_board_rev_a_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB data-line protection device principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| ESD0 | USBLC6-2SC6 | 1 → USB_DM, 2 → GND, 3 → USB_DP, 4 → USB_DP, 5 → VBUS, 6 → USB_DM | Protection device name, data pair and return | [B52](../../../functional_block_protection_transient_suppression/example/example_0006/README.md) |

Verify the protected lines, clamp path and device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
