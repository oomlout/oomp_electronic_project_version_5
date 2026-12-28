<!-- atlas-category:start -->
# UART · Micro Mod Asset Tracker Firmware Update Tool

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0200 · 5e11f3

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_asset_tracker_update_tool_micro_mod_asset_tracker_firmware_update_tool_current/README.md) · [Board pattern](../../../board_pattern_programmer_usb_uart/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_asset_tracker_update_tool_micro_mod_asset_tracker_firmware_update_tool_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J5 | MICROMOD-2222 | 17 → SARA_TXD_I, 19 → SARA_RXD_O | Signal names on the same connector | [B13](../../../functional_block_connector_micromod/example/example_0006/README.md) |
| U2 | CH340C | 2 → TXO, 3 → RXI | Signal names on the same device | [B2](../../../functional_block_communication_usb_uart_ch340/example/example_0020/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Micro Mod Asset Tracker Firmware Update Tool](summary.svg)](summary.svg)
<!-- atlas-category:end -->
