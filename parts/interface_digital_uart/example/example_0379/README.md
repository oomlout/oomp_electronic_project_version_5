<!-- atlas-category:start -->
# UART · Reference Station

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0379 · b441a6

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_rtk_reference_station_reference_station_current/README.md) · [Board pattern](../../../board_pattern_gnss_reference_station/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_rtk_reference_station_reference_station_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 151.765 × 101.6 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J13 | CONN_10_3.5MM_RA_HEADER | 2 → ESP17/TXD, 3 → ESP16/RXD, 4 → ZED_TX2, 5 → ZED_RX2 | Signal names on the same connector | [B122](../../../functional_block_connector_terminal/example/example_0220/README.md) |
| U1 | ESP-WROOM-32E | 6 → ESP34/TX_RDY, 27 → ESP16/RXD, 28 → ESP17/TXD | Signal names on the same device | [B8](../../../functional_block_controller_microcontroller_esp32/example/example_0051/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Reference Station](summary.svg)](summary.svg)
<!-- atlas-category:end -->
