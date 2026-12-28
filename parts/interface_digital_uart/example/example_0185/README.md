<!-- atlas-category:start -->
# UART · Spark Fun GPS Evaluation Board GP 2106

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0185 · 55b93e

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_gps_evaluation_board_gp_2106_spark_fun_gps_evaluation_board_gp_2106_current/README.md) · [Board pattern](../../../board_pattern_gnss_uart/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_gps_evaluation_board_gp_2106_spark_fun_gps_evaluation_board_gp_2106_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 26.67 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP6 | FTDI_BASICPTH | RXI → TX, TXO → RX | Signal names on the same connector | [B10](../../../functional_block_connector_uart/example/example_0017/README.md) |
| U1 | GP-2106 | RX → RX_I, TX → TX_O | Signal names on the same device | [B7](../../../functional_block_communication_gnss_gp2106/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun GPS Evaluation Board GP 2106](summary.svg)](summary.svg)
<!-- atlas-category:end -->
