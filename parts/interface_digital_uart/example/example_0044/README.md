<!-- atlas-category:start -->
# UART · Spark Fun ESP8266 Wi Fi Shield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0044 · 14ee5a

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_esp8266_wi_fi_shield_spark_fun_esp8266_wi_fi_shield_current/README.md) · [Board pattern](../../../board_pattern_radio_shield_uart/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp8266_wi_fi_shield_spark_fun_esp8266_wi_fi_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 59.69 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | FTDI_BASICPTH | RXI → TX_HIGH, TXO → RX_HIGH | Signal names on the same connector | [B26](../../../functional_block_connector_uart/example/example_0008/README.md) |
| JP3 | ARDUINO_R3_SHIELDNOLABELS | D8 → ARD_SW_RX, D9 → ARD_SW_TX, RX → ARD_HW_RX, TX → ARD_HW_TX | Signal names on the same connector | [B23](../../../functional_block_connector_arduino/example/example_0031/README.md) |
| S1 | DPDT | 1 → ARD_HW_TX, 2 → RX_HIGH, 3 → ARD_SW_TX, 4 → ARD_HW_RX, 5 → TX_HIGH, 6 → ARD_SW_RX | Signal names on the same device | [B27](../../../functional_block_input_switch/example/example_0457/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun ESP8266 Wi Fi Shield](summary.svg)](summary.svg)
<!-- atlas-category:end -->
