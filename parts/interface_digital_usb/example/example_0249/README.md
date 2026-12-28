<!-- atlas-category:start -->
# USB data · Spectacle Director Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0249 · ac050a

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_spectacle_director_board_spectacle_director_board_current/README.md) · [Board pattern](../../../board_pattern_controller_audio/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spectacle_director_board_spectacle_director_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 55.88 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB_MICRO-B_FEMALE-SMT | D+ → USB_D+, D- → USB_D- | Signal names on the same connector | [B21](../../../functional_block_connector_usb/example/example_0317/README.md) |
| U2 | ATSAMD21G-A | 33 → USB_D-, 34 → USB_D+ | Signal names on the same device | [B12](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0007/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Spectacle Director Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
