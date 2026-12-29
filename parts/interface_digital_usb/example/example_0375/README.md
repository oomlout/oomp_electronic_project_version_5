<!-- atlas-category:start -->
# USB data · CP2102N-Breakout_v10

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0375 · dc450d

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_watterott_cp2102_n_breakout_cp2102_n_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_uart/example/example_0025/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_cp2102_n_breakout_cp2102_n_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 29 × 16 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | D_ESD5V3U2U-03F | 1 → D_N, 2 → D_P | Signal names on the same device | [B1](../../../functional_block_connector_usb_micro_b/example/example_0004/README.md) |
| IC1 | CP2102N-QFN24 | 3 → D_P, 4 → D_N | Signal names on the same device | [B2](../../../functional_block_communication_usb_uart/example/example_0012/README.md) |
| USB0 | USB-MICROB-2 | D+ → D_P, D- → D_N | Signal names on the same connector | [B1](../../../functional_block_connector_usb_micro_b/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on CP2102N-Breakout_v10](summary.svg)](summary.svg)
<!-- atlas-category:end -->
