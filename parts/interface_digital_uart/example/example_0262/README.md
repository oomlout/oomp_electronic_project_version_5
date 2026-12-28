<!-- atlas-category:start -->
# UART · ESP32 Lo Ra 1 Channel Gateway

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0262 · 7c83a9

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_esp32_lo_ra_1_ch_gateway_esp32_lo_ra_1_channel_gateway_current/README.md) · [Board pattern](../../../board_pattern_radio_gateway_lora/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp32_lo_ra_1_ch_gateway_esp32_lo_ra_1_channel_gateway_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 45.72 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J5 | CONN_10NO_SILK_PTH_FEMALE | 8 → RXI, 9 → TXO | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0110/README.md) |
| U2 | ESP-WROOM-32NARROW | 34 → RXI, 35 → TXO | Signal names on the same device | [B6](../../../functional_block_controller_module_esp32/example/example_0003/README.md) |
| U3 | CH340C | 2 → RXI, 3 → TXO | Signal names on the same device | [B10](../../../functional_block_communication_usb_uart_ch340/example/example_0023/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on ESP32 Lo Ra 1 Channel Gateway](summary.svg)](summary.svg)
<!-- atlas-category:end -->
