<!-- atlas-category:start -->
# USB data · Black Board Artemis

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0227 · 9ea8de

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_black_board_artemis_black_board_artemis_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0016/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_black_board_artemis_black_board_artemis_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J5 | USB Female Type C Connector | A6 → D+, A7 → D-, B6 → D+, B7 → D- | Signal names on the same connector | [B37](../../../functional_block_connector_usb/example/example_0308/README.md) |
| JP14 | USB_SOLDER_PADS | D+ → D+, D- → D- | Signal names on the same connector | [B38](../../../functional_block_connector_usb_solder_pads/example/example_0001/README.md) |
| U5 | CH340C | 5 → D+, 6 → D- | Signal names on the same device | [B26](../../../functional_block_communication_usb_uart_ch340/example/example_0021/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Black Board Artemis](summary.svg)](summary.svg)
<!-- atlas-category:end -->
