<!-- atlas-category:start -->
# USB data · Micro Mod Asset Tracker

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0348 · f72512

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_asset_tracker_micro_mod_asset_tracker_current/README.md) · [Board pattern](../../../board_pattern_radio_cellular/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_asset_tracker_micro_mod_asset_tracker_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 76.2 × 76.2 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB_C_4-LAYER_PADS | A6 → USB_D+, A7 → USB_D-, B6 → USB_D+, B7 → USB_D- | Signal names on the same connector | [B1](../../../functional_block_connector_usb/example/example_0382/README.md) |
| J18 | SARA_USB | 1 → SARA_USB_D-, 2 → SARA_USB_D+ | Signal names on the same connector | [B124](../../../functional_block_connector_header_usb/example/example_0001/README.md) |
| J4 | MICROMOD-2222-C | 3 → USB_D+, 5 → USB_D- | Signal names on the same connector | [B128](../../../functional_block_connector_socket_micromod/example/example_0011/README.md) |
| U1 | SARA-R510M8S | 28 → SARA_USB_D-, 29 → SARA_USB_D+ | Signal names on the same device | [B87](../../../functional_block_communication_cellular/example/example_0009/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Micro Mod Asset Tracker](summary.svg)](summary.svg)
<!-- atlas-category:end -->
