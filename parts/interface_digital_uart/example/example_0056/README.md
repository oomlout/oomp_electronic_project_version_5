<!-- atlas-category:start -->
# UART · Spark Fun Wi Fi Shield DA16200

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0056 · 19650e

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_wi_fi_shield_da16200_spark_fun_wi_fi_shield_da16200_current/README.md) · [Board pattern](../../../board_pattern_shield_wifi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_wi_fi_shield_da16200_spark_fun_wi_fi_shield_da16200_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 59.69 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| B1 | ARDUINO_UNO_R3_SHIELD | D8 → ARD_SW_RX, D9 → ARD_SW_TX, RX → ARD_HW_RX, TX → ARD_HW_TX | Signal names on the same connector | [B20](../../../functional_block_connector_header_arduino/example/example_0009/README.md) |
| S1 | DPDT | 1 → ARD_HW_RX, 3 → ARD_SW_RX, 4 → ARD_HW_TX, 6 → ARD_SW_TX | Signal names on the same device | [B22](../../../functional_block_input_switch/example/example_0463/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun Wi Fi Shield DA16200](summary.svg)](summary.svg)
<!-- atlas-category:end -->
