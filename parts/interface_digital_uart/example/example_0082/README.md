<!-- atlas-category:start -->
# UART · Adafruit ESP32 Feather

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0082 · 27b301

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_esp32_feather_v2_pcb_adafruit_esp32_feather_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_feather/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_esp32_feather_v2_pcb_adafruit_esp32_feather_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC3 | CP2102N-24 | 20 → TXD0, 21 → RXD0 | Signal names on the same device | [B23](../../../functional_block_communication_usb_uart_cp2102/example/example_0001/README.md) |
| JP1 | HEADER-1X16ROUND | 2 → TX/IO8, 3 → RX/IO7 | Signal names on the same connector | [B24](../../../functional_block_connector_header/example/example_0209/README.md) |
| X3 | ESP32-PICO-MINI-02MINI | 27 → RX/IO7, 28 → TX/IO8, 30 → RXD0, 31 → TXD0 | Signal names on the same connector | [B7](../../../functional_block_controller_microcontroller_esp32/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit ESP32 Feather](summary.svg)](summary.svg)
<!-- atlas-category:end -->
