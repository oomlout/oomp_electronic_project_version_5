<!-- atlas-category:start -->
# UART · Spark Fun Digi XBee Arduino Shield Qwiic

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0060 · 1ac96f

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_arduino_shield_usb_c_spark_fun_digi_xbee_arduino_shield_qwiic_current/README.md) · [Board pattern](../../../board_pattern_shield_xbee/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_arduino_shield_usb_c_spark_fun_digi_xbee_arduino_shield_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 53.34 × 59.69 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| B1 | ARDUINO_UNO_R3_SHIELDNOLABELS | D2 → D_RX, D3 → D_TX | Signal names on the same connector | [B32](../../../functional_block_connector_header_arduino/example/example_0010/README.md) |
| J2 | XBEE_UPDATEXBEE_SMD | 2 → D13/TXO, 3 → D14/RXI | Signal names on the same connector | [B33](../../../functional_block_connector_header_xbee/example/example_0001/README.md) |
| J6 | CONN_10NO_SILK_PTH_FEMALE | 2 → D13/TXO, 3 → D14/RXI | Signal names on the same connector | [B31](../../../functional_block_connector_header/example/example_1511/README.md) |
| S4 | SWITCH-DPDT-SMD-AYZ0202 | 1 → D_TX_JUMP, 2 → D13/TXO, 4 → D_RX_JUMP, 5 → D14/RXI | Signal names on the same device | [B36](../../../functional_block_input_switch/example/example_0466/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun Digi XBee Arduino Shield Qwiic](summary.svg)](summary.svg)
<!-- atlas-category:end -->
