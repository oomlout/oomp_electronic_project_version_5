<!-- atlas-category:start -->
# USB data · Micro Mod Artemis Processor Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [USB data](../../README.md)

interface_digital_usb · example_0106 · 484015

Look for a differential data pair. A USB-shaped power input alone does not establish a data connection.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_artemis_processor_micro_mod_artemis_processor_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_micromod/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_artemis_processor_micro_mod_artemis_processor_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | MICROMOD-2222 | 3 → USB_D+, 5 → USB_D-, 17 → TX1/ADC_D-, 63 → ADC_D+, 65 → TX1/ADC_D- | Signal names on the same connector | [B22](../../../functional_block_connector_card_edge/example/example_0002/README.md) |
| U1 | ARTEMIS_MODULESMD | ~AD12 → TX1/ADC_D-, ~AD13 → ADC_D+ | Signal names on the same device | [B2](../../../functional_block_controller_module_artemis/example/example_0004/README.md) |
| U6 | CH340E_MSOP10 | 1 → USB_D+, 2 → USB_D- | Signal names on the same device | [B21](../../../functional_block_communication_usb_uart_ch340/example/example_0018/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![USB data on Micro Mod Artemis Processor Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
