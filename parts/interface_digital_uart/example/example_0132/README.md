<!-- atlas-category:start -->
# UART · Spark Fun open Scale

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0132 · 3bf145

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_open_scale_spark_fun_open_scale_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_load_cell/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_open_scale_spark_fun_open_scale_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 55.88 × 46.99 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP9 | FTDI_BASIC | RXI → TXD, TXO → RXD | Signal names on the same connector | [B40](../../../functional_block_connector_header_io/example/example_0005/README.md) |
| U4 | ATMEGA328P_TQFP | 30 → RXD, 31 → TXD | Signal names on the same device | [B7](../../../functional_block_controller_microcontroller_atmega328/example/example_0014/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun open Scale](summary.svg)](summary.svg)
<!-- atlas-category:end -->
