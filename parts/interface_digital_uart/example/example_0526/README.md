<!-- atlas-category:start -->
# UART · Spark Fun Thing Plus NORA W306

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0526 · fc9a1c

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_nora_w306_spark_fun_thing_plus_nora_w306_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_nora_w306/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_nora_w306_spark_fun_thing_plus_nora_w306_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | THING_PLUS_LOGICAL | 14 → PB1/LP_UART_TXD/A2, 15 → PB2/LP_UART_RXD/A1 | Signal names on the same connector | [B50](../../../functional_block_connector_header_thing_plus/example/example_0014/README.md) |
| U1 | UBLOX_NORA_W306 | D8 → PB1/LP_UART_TXD/A2, E8 → PB2/LP_UART_RXD/A1 | Signal names on the same device | [B8](../../../functional_block_controller_module_nora_w306/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun Thing Plus NORA W306](summary.svg)](summary.svg)
<!-- atlas-category:end -->
