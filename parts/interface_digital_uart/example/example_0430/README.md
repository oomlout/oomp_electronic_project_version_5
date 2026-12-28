<!-- atlas-category:start -->
# UART · SparkFun Allband GNSS RTK Breakout - mosaic-G5 P3

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0430 · ce13b9

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_mosaic_g5_p3_spark_fun_gnss_mosaic_g5_p3_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_mosaic_g5_p3_spark_fun_gnss_mosaic_g5_p3_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 43.18 × 43.18 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D10 | DF5A5.6LFU | 1 → TX1, 3 → TX2, 5 → RX1 | Signal names on the same device | [B10](../../../functional_block_analog_diode/example/example_0563/README.md) |
| J6 | Conn_01x11 | 5 → RX2, 8 → TX2, 9 → TX1, 10 → RX1 | Signal names on the same connector | [B25](../../../functional_block_connector_header/example/example_2690/README.md) |
| U3 | mosaic-G5 P3 | 9 → RX1, 10 → TX1, 25 → TX2, 29 → RX2 | Signal names on the same device | [B15](../../../functional_block_communication_gnss/example/example_0021/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on SparkFun Allband GNSS RTK Breakout - mosaic-G5 P3](summary.svg)](summary.svg)
<!-- atlas-category:end -->
