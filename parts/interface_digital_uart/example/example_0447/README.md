<!-- atlas-category:start -->
# UART · SparkFun Quadband GNSS RTK with Heading Breakout - LG580P (Qwiic)

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0447 · d81fcc

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_lg580_p_spark_fun_gnss_lg580_p_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_lg580_p_spark_fun_gnss_lg580_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 43.18 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | Conn_01x06 | 2 → TXD2, 3 → RXD2 | Signal names on the same connector | [B35](../../../functional_block_connector_header/example/example_2756/README.md) |
| J6 | Conn_01x09 | 5 → RXD2, 6 → TXD2 | Signal names on the same connector | [B36](../../../functional_block_connector_header/example/example_2757/README.md) |
| U3 | LG580P | 17 → RXD1, 18 → TXD1, 19 → RXD2, 20 → TXD2, 27 → TXD3, 28 → RXD3 | Signal names on the same device | [B27](../../../functional_block_communication_gnss/example/example_0024/README.md) |
| U4 | CH342F | 20 → TXD1, 21 → RXD1 | Signal names on the same device | [B28](../../../functional_block_communication_usb_uart_ch342/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on SparkFun Quadband GNSS RTK with Heading Breakout - LG580P (Qwiic)](summary.svg)](summary.svg)
<!-- atlas-category:end -->
