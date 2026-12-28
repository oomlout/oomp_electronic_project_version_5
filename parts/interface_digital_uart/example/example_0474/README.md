<!-- atlas-category:start -->
# UART · Big Time

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0474 · e7ebc1

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_big_time_big_time_current/README.md) · [Board pattern](../../../board_pattern_realtime_clock_segment/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_big_time_big_time_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 43.18 × 43.18 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | FTDI_BASICPTH | RXI → TXO, TXO → RXI | Signal names on the same connector | [B6](../../../functional_block_connector_uart/example/example_0040/README.md) |
| U1 | ATMEGA328P_PDIP_EZ | 2 → RXI, 3 → TXO | Signal names on the same device | [B2](../../../functional_block_controller_microcontroller_atmega328/example/example_0042/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Big Time](summary.svg)](summary.svg)
<!-- atlas-category:end -->
