<!-- atlas-category:start -->
# UART · Spark Fun RTK EVK

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0004 · 01de2e

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_evk_spark_fun_rtk_evk_current/README.md) · [Board pattern](../../../board_pattern_gnss_reference_station/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_evk_spark_fun_rtk_evk_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 151.765 × 101.6 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J13 | CONN_10_3.5MM_RA_HEADER | 3 → ZED_TX2, 4 → ZED_RX2 | Signal names on the same connector | [B157](../../../functional_block_connector_terminal/example/example_0155/README.md) |
| U1 | ESP32-WROVER-IE | 9 → ESP33/ZED_RXI, 10 → ESP25/ZED_TXO | Signal names on the same device | [B10](../../../functional_block_controller_microcontroller_esp32/example/example_0036/README.md) |
| U4 | U-BLOX_ZED-F9P | 42 → ESP25/ZED_TXO, 43 → ESP33/ZED_RXI | Signal names on the same device | [B123](../../../functional_block_communication_gnss/example/example_0003/README.md) |
| U5 | U-BLOX_NEO-D9S-00B | 20 → NEO_TXO, 21 → NEO_RXI | Signal names on the same device | [B122](../../../functional_block_communication_gnss/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun RTK EVK](summary.svg)](summary.svg)
<!-- atlas-category:end -->
