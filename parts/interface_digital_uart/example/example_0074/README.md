<!-- atlas-category:start -->
# UART · Wireless Motor Driver Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0074 · 2315f0

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_wireless_motor_driver_shield_wireless_motor_driver_shield_current/README.md) · [Board pattern](../../../board_pattern_driver_motor_shield/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_wireless_motor_driver_shield_wireless_motor_driver_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 59.69 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| S2 | DPDT | 1 → D0/RXI, 2 → XBEE_RXI, 3 → A0/SW_RXI, 4 → D1/TXO, 5 → XBEE_TXO, 6 → A1/SW_TXO | Signal names on the same device | [B61](../../../functional_block_input_switch/example/example_0481/README.md) |
| U2 | ARDUINO | A0 → A0/SW_RXI, A1 → A1/SW_TXO, RX → D0/RXI, TX → D1/TXO | Signal names on the same connector | [B59](../../../functional_block_connector_header_arduino/example/example_0011/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Wireless Motor Driver Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
