<!-- atlas-category:start -->
# UART · Adafruit ESP8266 Feather

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0339 · a3a917

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_esp8266_huzzah_pcb_adafruit_esp8266_feather_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp8266/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_esp8266_huzzah_pcb_adafruit_esp8266_feather_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | CP2104 | 20 → TXD, 21 → USB_RX | Signal names on the same device | [B3](../../../functional_block_communication_usb_uart_cp2104/example/example_0007/README.md) |
| JP1 | HEADER-1X16ROUND | 2 → TXD, 3 → RXD | Signal names on the same connector | [B14](../../../functional_block_connector_header/example/example_0796/README.md) |
| X2 | ESP-12 | 15 → RXD, 16 → TXD | Signal names on the same connector | [B6](../../../functional_block_controller_microcontroller_esp8266/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit ESP8266 Feather](summary.svg)](summary.svg)
<!-- atlas-category:end -->
