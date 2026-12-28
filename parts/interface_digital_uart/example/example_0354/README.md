<!-- atlas-category:start -->
# UART · Menta

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0354 · a8a860

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_menta_pcb_menta_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0022/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_menta_pcb_menta_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 91.44 × 56.896 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | ATMEGA168P | 2 → RXD, 3 → TXD | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atmega168/example/example_0004/README.md) |
| JP5 | PINHD-1X8CLEANBIG | 7 → TXD, 8 → RXD | Signal names on the same connector | [B13](../../../functional_block_connector_header/example/example_0834/README.md) |
| JP7 | PINHD-1X6CLEAN | 4 → RXD, 5 → TXD | Signal names on the same connector | [B15](../../../functional_block_connector_uart/example/example_0004/README.md) |
| U$2 | ARDUINO-NOHOLE | D0 → RXD, D1 → TXD | Signal names on the same connector | [B9](../../../functional_block_connector_arduino/example/example_0020/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Menta](summary.svg)](summary.svg)
<!-- atlas-category:end -->
