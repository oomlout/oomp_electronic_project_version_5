<!-- atlas-category:start -->
# UART · Adafruit Feather 328 P

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0144 · 44504f

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_adafruit_adafruit_feather_328_p_pcb_adafruit_feather_328_p_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_feather_328_p_pcb_adafruit_feather_328_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | CP2104 | 20 → D1/TX, 21 → RXD | Signal names on the same device | [B4](../../../functional_block_communication_usb_uart_cp2104/example/example_0003/README.md) |
| IC2 | ATMEGA328P | 30 → D0/RX, 31 → D1/TX | Signal names on the same device | [B10](../../../functional_block_controller_microcontroller_atmega328/example/example_0003/README.md) |
| JP1 | HEADER-1X16ROUND | 2 → D1/TX, 3 → D0/RX | Signal names on the same connector | [B16](../../../functional_block_connector_header/example/example_0383/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Adafruit Feather 328 P](summary.svg)](summary.svg)
<!-- atlas-category:end -->
