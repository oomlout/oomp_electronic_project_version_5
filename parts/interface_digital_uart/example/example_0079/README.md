<!-- atlas-category:start -->
# UART · Spark Fun Simblee Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0079 · 261146

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_simblee_breakout_board_spark_fun_simblee_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_bluetooth/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_simblee_breakout_board_spark_fun_simblee_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | ARDUINO_SERIAL_PROGRAMPTH | 2 → TXO, 3 → RXI | Signal names on the same connector | [B6](../../../functional_block_connector_header/example/example_1577/README.md) |
| JP4 | M18_ | 6 → RXI_PROTECTED, 7 → TXO | Signal names on the same connector | [B8](../../../functional_block_connector_header/example/example_1579/README.md) |
| U2 | RFD77101 | 23 → TXO, 25 → RXI_PROTECTED | Signal names on the same device | [B4](../../../functional_block_communication_radio_rfd77101/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun Simblee Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->
