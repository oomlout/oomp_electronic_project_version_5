<!-- atlas-category:start -->
# UART · Spark Fun Wireless Joy Stick

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0263 · 7c9cc0

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_wireless_joystick_spark_fun_wireless_joy_stick_current/README.md) · [Board pattern](../../../board_pattern_input_joystick/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_wireless_joystick_spark_fun_wireless_joy_stick_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 101.6 × 50.8 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U5 | XBEE-2B3 | 2 → D0/RXI, 3 → D1/TXO | Signal names on the same connector | [B23](../../../functional_block_connector_xbee/example/example_0004/README.md) |
| U8 | ATSAMD21G-A | 15 → D1/TXO, 16 → D0/RXI, 39 → TX_LED, 48 → RX_LED | Signal names on the same device | [B11](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun Wireless Joy Stick](summary.svg)](summary.svg)
<!-- atlas-category:end -->
