<!-- atlas-category:start -->
# UART · ATmega128 RFA1 Dev Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0055 · 1832cb

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_atmega128_rfa1_dev_atmega128_rfa1_dev_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_atmega128_rfa1_dev_atmega128_rfa1_dev_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 57.15 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | ARDUINO_UNO_R3 | RX → RX0, TX → TX0 | Signal names on the same connector | [B19](../../../functional_block_connector_arduino/example/example_0032/README.md) |
| JP3 | M06SIP-NS | 1 → RX1, 2 → TX1 | Signal names on the same connector | [B26](../../../functional_block_connector_header/example/example_1498/README.md) |
| JP9 | FTDI | RXI → TX0, TXO → RX0 | Signal names on the same connector | [B20](../../../functional_block_connector_contact/example/example_0126/README.md) |
| U1 | ATMEGA128RFA1 | 27 → RX1, 28 → TX1, 46 → RX0, 47 → TX0 | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atmega128rfa1/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on ATmega128 RFA1 Dev Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->
