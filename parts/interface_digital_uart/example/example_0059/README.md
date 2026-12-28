<!-- atlas-category:start -->
# UART · OSHCamp 2023 Badge

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0059 · 1a3356

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_electrolama_oshcamp23_badge_oshcamp23_badge_current/README.md) · [Board pattern](../../../board_pattern_controller_badge/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_electrolama_oshcamp23_badge_oshcamp23_badge_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 75 × 120 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | INTERFACE-CH343G | 2 → /PC_TX, 3 → /PC_RX | Signal names on the same device | [B26](../../../functional_block_communication_usb_uart_ch343/example/example_0004/README.md) |
| IC3 | WMCU-ESP8285H16 | 25 → /IO3_RX, 26 → /IO1_TX | Signal names on the same device | [B3](../../../functional_block_controller_microcontroller_esp8285/example/example_0001/README.md) |
| J1 |  61030621121  | 3 → /PC_RX, 5 → /PC_TX | Signal names on the same connector | [B31](../../../functional_block_connector_header/example/example_1280/README.md) |
| MOD1 | ESP-12S | RXD/IO3 → /IO3_RX, TXD/IO1 → /IO1_TX | Signal names on the same device | [B4](../../../functional_block_controller_module_esp12/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on OSHCamp 2023 Badge](summary.svg)](summary.svg)
<!-- atlas-category:end -->
