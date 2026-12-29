<!-- atlas-category:start -->
# UART · HDMI-Display_v11

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0548 · dce910

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/README.md) · [Board pattern](../../../board_pattern_display_hdmi/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 52 × 52 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC4 | ATMEGA32U4-MU | 20 → RXD, 21 → TXD | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller/example/example_0010/README.md) |
| RPI0 | MA08-2 | 8 → LV_RXD, 10 → LV_TXD | Signal names on the same connector | [B10](../../../functional_block_connector_header_power_data/example/example_0055/README.md) |
| T7 | BSS138PS | 1 → LV_RXD, 3 → TXD, 4 → LV_TXD, 6 → RXD | Signal names on the same device | [B9](../../../functional_block_interface_level_translation/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on HDMI-Display_v11](summary.svg)](summary.svg)
<!-- atlas-category:end -->
