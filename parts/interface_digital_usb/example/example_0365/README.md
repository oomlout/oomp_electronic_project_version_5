<!-- atlas-category:start -->
# USB data · Base Block

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0365 · ff5855

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_edison_base_block_base_block_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_uart/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_edison_base_block_base_block_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 30.48 × 44.45 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| E1 | EDISON_CONNECTOR_FULLMOUNTING_HOLES | 16 → USB_DP, 18 → USB_DN | Signal names on the same connector | [B13](../../../functional_block_connector_host_edison/example/example_0003/README.md) |
| U$3 | EDISON_CONNECTOR_FULLHEADER | 16 → USB_DP, 18 → USB_DN | Signal names on the same connector | [B12](../../../functional_block_connector_header_edison/example/example_0002/README.md) |
| U3 | USB-ABCONN-11794 | D+1 → USB_DP, D-1 → USB_DN | Signal names on the same connector | [B14](../../../functional_block_connector_usb/example/example_0394/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Base Block](summary.svg)](summary.svg)
<!-- atlas-category:end -->
