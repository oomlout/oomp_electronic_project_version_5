<!-- atlas-category:start -->
# UART · Spark Fun Artemis Global Tracker

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0291 · 88f851

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_artemis_global_tracker_spark_fun_artemis_global_tracker_current/README.md) · [Board pattern](../../../board_pattern_gnss_tracker/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_artemis_global_tracker_spark_fun_artemis_global_tracker_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 63.5 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | CH340E_MSOP10 | 8 → ARTEMIS_RX0, 9 → ARTEMIS_TX0 | Signal names on the same device | [B67](../../../functional_block_communication_usb_uart_ch340/example/example_0024/README.md) |
| U7 | ARTEMIS_MODULESMD | RXI-0 → ARTEMIS_RX0, TXO-0 → ARTEMIS_TX0 | Signal names on the same device | [B11](../../../functional_block_controller_module_artemis/example/example_0007/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun Artemis Global Tracker](summary.svg)](summary.svg)
<!-- atlas-category:end -->
