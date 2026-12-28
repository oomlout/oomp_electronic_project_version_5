<!-- atlas-category:start -->
# UART · Spark Fun Venus GPS SMA Connector

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0186 · 565307

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_venus_gps_sma_connector_spark_fun_venus_gps_sma_connector_current/README.md) · [Board pattern](../../../board_pattern_gnss_uart/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_venus_gps_sma_connector_spark_fun_venus_gps_sma_connector_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 29.21 × 17.78 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | MAIN | 3 → TX0, 4 → RX01 | Signal names on the same connector | [B14](../../../functional_block_connector_header/example/example_1870/README.md) |
| JP4 | AUX | 1 → RX1, 2 → TX1 | Signal names on the same connector | [B13](../../../functional_block_connector_header/example/example_1869/README.md) |
| U1 | VENUS638FLPX-L | 42 → RX0, 44 → TX0, 52 → RX1, 57 → TX1 | Signal names on the same device | [B8](../../../functional_block_communication_gnss_venus638/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun Venus GPS SMA Connector](summary.svg)](summary.svg)
<!-- atlas-category:end -->
