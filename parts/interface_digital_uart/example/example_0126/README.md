<!-- atlas-category:start -->
# UART · Spark Fun Artemis Open Log

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0126 · 3b0b72

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_open_log_artemis_spark_fun_artemis_open_log_current/README.md) · [Board pattern](../../../board_pattern_data_logger_artemis/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_open_log_artemis_spark_fun_artemis_open_log_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 30.48 × 30.48 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J4 | CONN_06NO_SILK_NO_POP | 2 → ARTEMIS_~{AD13/RX1}, 3 → ARTEMIS_~{AD12/TX1} | Signal names on the same connector | [B56](../../../functional_block_connector_header/example/example_1664/README.md) |
| U10 | CH340E | 8 → ARTEMIS_RX0, 9 → ARTEMIS_TX0 | Signal names on the same device | [B49](../../../functional_block_communication_usb_uart_ch340/example/example_0013/README.md) |
| U8 | ARTEMIS_MODULE | RXI-0 → ARTEMIS_RX0, TXO-0 → ARTEMIS_TX0, ~AD12 → ARTEMIS_~{AD12/TX1}, ~AD13 → ARTEMIS_~{AD13/RX1} | Signal names on the same device | [B9](../../../functional_block_controller_module_artemis/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun Artemis Open Log](summary.svg)](summary.svg)
<!-- atlas-category:end -->
