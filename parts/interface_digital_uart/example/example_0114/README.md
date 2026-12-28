<!-- atlas-category:start -->
# UART · Adafruit Itsy Bitsy ESP32

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0114 · 35afdc

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_itsy_bitsy_esp32_pcb_adafruit_itsy_bitsy_esp32_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_itsy_bitsy_esp32_pcb_adafruit_itsy_bitsy_esp32_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 35.56 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC4 | CH9102F | 20 → TXD0, 21 → RXD0 | Signal names on the same device | [B11](../../../functional_block_communication_usb_uart/example/example_0001/README.md) |
| JP2 | HEADER-1X14 | 13 → TX, 14 → RX | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_stemma_qt/example/example_0048/README.md) |
| X3 | ESP32-PICO-MINI-02MINI | 26 → TX, 28 → RX, 30 → RXD0, 31 → TXD0 | Signal names on the same connector | [B6](../../../functional_block_controller_microcontroller_esp32/example/example_0006/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit Itsy Bitsy ESP32](summary.svg)](summary.svg)
<!-- atlas-category:end -->
